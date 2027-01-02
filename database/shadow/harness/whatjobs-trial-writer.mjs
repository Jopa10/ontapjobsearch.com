// Supplier-scoped receipt writer. Production connection is opened only by explicitly enabled stage CLI.
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {gzipSync,gunzipSync} from 'node:zlib';
import {stableId,contentHash} from './importer.mjs';
import {readCurrentPublication} from './current-publication.mjs';
import {requireCurrentRecovery} from './daily-recovery-policy.mjs';

const source='WhatJobs', code='whatjobs';
const publicId=ref=>'whatjobs-'+createHash('sha256').update(ref).digest('hex');
const sort=v=>[...v].sort();
const day=v=>typeof v==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(v)&&new Date(v+'T00:00:00Z').toISOString().slice(0,10)===v;
const canon=v=>Array.isArray(v)?v.map(canon):v&&typeof v==='object'?Object.fromEntries(Object.keys(v).sort().map(k=>[k,canon(v[k])])):v;
const equal=(a,b)=>assert.deepEqual(canon(a),canon(b));
export function commercialAdvertiserExcluded(name){
 return ['placements24','glinc','whatjobsdirect'].includes(name.toLowerCase().replace(/[^a-z0-9]+/g,''));
}
export function validate(pkg, allowedScopes){
 assert.ok(day(pkg.date)&&typeof pkg.rulesRevision==='string'&&pkg.rulesRevision);
 assert.equal(pkg.sourceHealthy,true);
 assert.ok(Number.isSafeInteger(pkg.receivedCount)&&pkg.receivedCount>=0);
 assert.ok(pkg.limit==='FULL'||(Number.isSafeInteger(pkg.limit)&&pkg.limit>=0));
 assert.ok(Array.isArray(pkg.records)&&(pkg.limit==='FULL'||pkg.records.length<=pkg.limit)&&pkg.records.length<=pkg.receivedCount);
 const ids=new Set(),refs=new Set(),positions=new Set();
 for(const r of pkg.records){
  assert.ok(typeof r.providerId==='string'&&r.providerId.trim()===r.providerId&&r.providerId);
  assert.ok(!refs.has(r.providerId));refs.add(r.providerId);
  assert.equal(r.publicId,publicId(r.providerId));assert.ok(!ids.has(r.publicId));ids.add(r.publicId);
  assert.ok(Number.isSafeInteger(r.position)&&r.position>0&&!positions.has(r.position));positions.add(r.position);
  assert.ok(r.scopes.length>0&&new Set(r.scopes).size===r.scopes.length&&r.scopes.every(s=>allowedScopes.has(s)));
  assert.equal(r.display.source,source);assert.equal(r.display.job_id,r.publicId);
  for(const k of ['title','company','location','description','apply_url'])assert.ok(typeof r.display[k]==='string'&&r.display[k].trim());
  assert.ok(!commercialAdvertiserExcluded(r.display.company), 'Commercially excluded advertiser');
  const u=new URL(r.display.apply_url);assert.ok(['https:','http:'].includes(u.protocol)&&!u.username&&!u.password);
  if(r.display.posted_date){
   assert.ok(day(r.display.posted_date));
   const age=(Date.parse(pkg.date)-Date.parse(r.display.posted_date))/86400000;assert.ok(age>=0&&age<=14);
  }else{assert.equal(r.display.posted_date,'');assert.ok(!r.display.posted_date_basis,'Missing date with asserted basis');}
  if(r.display.closing_date){assert.ok(day(r.display.closing_date)&&r.display.closing_date>=pkg.date);}
 }
}
function auditRows(pkg){
 assert.ok(Array.isArray(pkg.duplicateDecisions));
 assert.ok(pkg.duplicateDecisions.length<=pkg.receivedCount);
 const ids=new Set(),accepted=new Set(pkg.records.map(r=>r.publicId));
 const reasons={identity:['id_collision_held'],exact_content:['exact_content_held'],factual:['possible_factual_match_held'],similarity:['strong_same_employer_content_match','possible_match_review','same_supplier_template_held']};
 return pkg.duplicateDecisions.map(r=>{
  assert.deepEqual(Object.keys(r).sort(),['providerId','candidateId','matchedId','matchedSource','matchType','decision','reason','similarityScore'].sort());
  for(const k of ['providerId','candidateId','matchedId','matchedSource','matchType','decision','reason'])assert.ok(typeof r[k]==='string'&&r[k].trim());
  assert.equal(r.candidateId,publicId(r.providerId));assert.ok(!ids.has(r.candidateId));ids.add(r.candidateId);
  assert.ok(Object.hasOwn(reasons,r.matchType)&&reasons[r.matchType].includes(r.reason));
  if(r.matchType==='similarity'){
   if(r.reason==='same_supplier_template_held'){
    assert.equal(r.decision,'held');assert.equal(r.matchedSource,'WhatJobs');assert.ok(!accepted.has(r.candidateId));
   }else{assert.equal(r.decision,'review');assert.equal(r.matchedSource,'JobG8');}
   assert.ok(Number.isFinite(r.similarityScore)&&r.similarityScore>=0&&r.similarityScore<=1);
  }else{assert.equal(r.decision,'held');assert.equal(r.similarityScore,null);assert.ok(!accepted.has(r.candidateId));}
  return r;
 }).sort((a,b)=>a.candidateId.localeCompare(b.candidateId));
}
async function readDuplicateDecisions(c,runId){
 return (await c.query(`SELECT provider_id AS "providerId",candidate_id AS "candidateId",matched_id AS "matchedId",matched_source AS "matchedSource",match_type AS "matchType",decision,reason,similarity_score AS "similarityScore" FROM ontap_shadow.whatjobs_duplicate_decisions WHERE feed_run_id=$1 ORDER BY candidate_id`,[runId])).rows;
}
async function guard(c,production=false){
 if(production){
  assert.equal(process.env.GITHUB_REF,'refs/heads/main');
  assert.equal(process.env.ONTAP_WHATJOBS_TRIAL_ENABLED,'true');
  assert.equal(process.env.WHATJOBS_CONFIRM,'STAGE_WHATJOBS');
  const identity=(await c.query("SELECT current_database() db,current_user role,pg_database_size(current_database())::text bytes")).rows[0];
  assert.equal(identity.db,'neondb');assert.equal(identity.role,'ontap_prod_daily_writer');
  assert.equal(c.connection?.stream?.encrypted,true);
  assert.ok(Number(identity.bytes)+64*1024*1024<838860800,'Production database reserve insufficient');
  return;
 }
 const q=(await c.query("SELECT current_database() db,current_user role,inet_server_addr()::text addr")).rows[0];
 assert.equal(q.db,'preview');assert.equal(q.role,'preview');assert.ok(q.addr&&(/^(127\.|172\.|192\.168\.|10\.)/.test(q.addr)||q.addr==='::1'));
}
// Read only the exact accepted receipt, never an older feed on a failed day.
export async function readWhatJobs(c,date){
 const run=(await c.query("SELECT f.id,f.source_checksum,f.diagnostics FROM ontap_shadow.feed_runs f JOIN ontap_shadow.suppliers s ON s.id=f.supplier_id WHERE s.code=$1 AND f.feed_date=$2 AND f.status='accepted' AND f.feed_key=$3",[code,date,'whatjobs-selected:'+date])).rows[0];
 if(!run)return null;
 const rows=(await c.query("SELECT j.public_id AS \"publicId\",a.supplier_job_id AS \"providerId\",aa.source_row_position AS position,a.raw_payload AS display,a.apply_url,a.content_hash,aa.payload_sha256,d.evidence->'scopes' AS scopes FROM ontap_shadow.feed_runs f JOIN ontap_shadow.advert_appearances aa ON aa.feed_run_id=f.id AND aa.supplier_id=f.supplier_id JOIN ontap_shadow.supplier_adverts a ON a.id=aa.advert_id AND a.supplier_id=f.supplier_id JOIN ontap_shadow.jobs j ON j.id=a.job_id JOIN ontap_shadow.selection_decisions d ON d.advert_id=a.id AND d.feed_run_id=f.id AND d.scope='whatjobs_selected' AND d.decision='include' WHERE f.id=$1 AND aa.seen_on=$2 ORDER BY aa.source_row_position",[run.id,date])).rows;
 const records=rows.map(({apply_url,content_hash,payload_sha256,...r})=>{
  assert.ok(r.display&&r.display.source===source&&r.display.job_id===r.publicId);
  assert.equal(r.publicId,publicId(r.providerId));assert.equal(apply_url,r.display.apply_url);
  assert.equal(contentHash(r.display),content_hash);assert.equal(payload_sha256,content_hash);
  return r;
 });
 assert.equal(records.length,run.diagnostics.selectedCount);
 assert.equal(contentHash(records),run.diagnostics.recordsHash);
 const duplicateDecisions=await readDuplicateDecisions(c,run.id);
 assert.equal(duplicateDecisions.length,run.diagnostics.duplicateCount);
 assert.equal(contentHash(duplicateDecisions),run.diagnostics.duplicateHash);
 return {date,runId:run.id,records,duplicateDecisions};
}
// Same-day replacement requires the exact authorised current JobG8 recovery.
// Superseded receipt and duplicate decisions remain historical; absence is not expiry.
export async function writeWhatJobs(c,pkg,allowedScopes,{production=false,expectedPrimaryHash=null,recoveryRunId=null}={}){
 await guard(c,production);validate(pkg,allowedScopes);
 if(production){assert.ok(expectedPrimaryHash);assert.ok([250,500,750,'FULL'].includes(pkg.limit));}
 const records=[...pkg.records].sort((a,b)=>a.position-b.position);
 const duplicateDecisions=auditRows(pkg);
 const checksum=contentHash({...pkg,records,duplicateDecisions});
 await c.query('BEGIN');
 try{
  // Same lock as the governed JobG8 writer. Never match against a changing master.
  await c.query("SELECT pg_advisory_xact_lock(hashtext('ontap_shadow:jobg8'))");
  await c.query("SELECT pg_advisory_xact_lock(hashtext('ontap_shadow:whatjobs'))");
  if(expectedPrimaryHash){
   const primary=await readCurrentPublication(c);
   assert.equal(primary.feedDate,pkg.date,'Stale JobG8 master');
   assert.equal(contentHash(primary),expectedPrimaryHash,'JobG8 master changed after selection');
  }
  const recovery=await requireCurrentRecovery(c,pkg.date,recoveryRunId);
  const supplier=(await c.query("INSERT INTO ontap_shadow.suppliers(code,name) VALUES($1,$2) ON CONFLICT(code) DO UPDATE SET name=excluded.name RETURNING id",[code,source])).rows[0].id;
  const latest=(await c.query("SELECT max(feed_date)::text AS date FROM ontap_shadow.feed_runs WHERE supplier_id=$1 AND status='accepted'",[supplier])).rows[0].date;
  assert.ok(!latest||pkg.date>=latest,'out-of-order snapshot');
  if(production){
   assert.ok(pkg.receivedCount>=5000,'Unexpectedly small WhatJobs feed');
   const recent=(await c.query("SELECT received_count FROM ontap_shadow.feed_runs WHERE supplier_id=$1 AND status='accepted' AND feed_date<$2 AND feed_key LIKE 'whatjobs-selected:%' ORDER BY feed_date DESC LIMIT 1",[supplier,pkg.date])).rows[0];
   if(recent)assert.ok(pkg.receivedCount>=recent.received_count/2,'WhatJobs feed has shrunk more than 50%; isolate this supplier');
  }
  const key='whatjobs-selected:'+pkg.date;
  let runId=stableId('run:whatjobs:'+key);
  const prior=(await c.query('SELECT id,source_checksum,status,diagnostics FROM ontap_shadow.feed_runs WHERE supplier_id=$1 AND feed_key=$2',[supplier,key])).rows[0];
  if(prior){
   assert.equal(prior.status,'accepted');
   if(prior.source_checksum===checksum){
    const result=await readWhatJobs(c,pkg.date);equal(result.records,records);equal(result.duplicateDecisions,duplicateDecisions);
    await c.query('COMMIT');return {replayed:true,...result};
   }
   assert.ok(recovery,'changed same-day package requires manual recovery');
   if(prior.diagnostics.recoveryRunId)assert.ok(BigInt(recovery)>BigInt(prior.diagnostics.recoveryRunId),'Recovery already used or stale');
   runId=stableId('run:whatjobs:'+key+':recovery:'+recovery);
   // Keep the historical receipt and permanent decisions, using a new run ID.
   // A transaction rollback restores the previous canonical key in full.
   await c.query("UPDATE ontap_shadow.feed_runs SET feed_key=$1,diagnostics=diagnostics||jsonb_build_object('supersededBy',$2::text) WHERE id=$3",['whatjobs-superseded:'+pkg.date+':'+prior.id,runId,prior.id]);
  }
  await c.query("INSERT INTO ontap_shadow.feed_runs(id,supplier_id,feed_key,feed_date,source_checksum,status,received_count,published_count,rules_revision,diagnostics) VALUES($1,$2,$3,$4,$5,'staged',$6,0,$7,$8)",[runId,supplier,key,pkg.date,checksum,pkg.receivedCount,pkg.rulesRevision,JSON.stringify({selectedCount:records.length,recordsHash:contentHash(records),duplicateCount:duplicateDecisions.length,duplicateHash:contentHash(duplicateDecisions),previewOnly:!production,...(recovery?{recoveryRunId:recovery,supersedesRunId:prior?.id??null}:{})})]);
  // Use bounded, parameterised batches under the existing single transaction
  // and advisory locks. The original identity checks, conflict predicates,
  // per-row hashes and decisions remain binding. No receipt is accepted until
  // the exact existing readback verifies every row.
  for(let i=0;i<records.length;i+=250){
   const batch=records.slice(i,i+250).map(r=>{
    const d=r.display,jid=stableId('job:whatjobs:'+r.providerId),aid=stableId('advert:whatjobs:'+r.providerId);
    return {jid,aid,provider_id:r.providerId,public_id:r.publicId,title:d.title,company:d.company,location:d.location,region:d.region??null,category:d.category??null,apply_url:d.apply_url,display:d,hash:contentHash(d),source_position:r.position,decision_id:stableId('whatjobs-selection:'+runId+':'+aid),evidence:{scopes:r.scopes}};
   });
   const json=JSON.stringify(batch);
   const expected=new Map(batch.map(r=>[r.provider_id,r]));
   const existing=(await c.query(
    'SELECT a.supplier_job_id AS provider_id,a.id,a.job_id,j.public_id FROM jsonb_to_recordset($1::jsonb) AS r(provider_id text) JOIN ontap_shadow.supplier_adverts a ON a.supplier_id=$2 AND a.supplier_job_id=r.provider_id JOIN ontap_shadow.jobs j ON j.id=a.job_id',
    [json,supplier])).rows;
   for(const old of existing){const r=expected.get(old.provider_id);assert.ok(r);assert.equal(old.id,r.aid);assert.equal(old.job_id,r.jid);assert.equal(old.public_id,r.public_id);}
   const jobs=await c.query(
    "INSERT INTO ontap_shadow.jobs(id,public_id,title,employer,location,region,role_family,first_seen,last_seen,publication_status) "+
    "SELECT r.jid,r.public_id,r.title,r.company,r.location,r.region,r.category,$2::date,$2::date,'withheld' FROM jsonb_to_recordset($1::jsonb) AS r(jid uuid,public_id text,title text,company text,location text,region text,category text) "+
    "ON CONFLICT(id) DO UPDATE SET title=excluded.title,employer=excluded.employer,location=excluded.location,region=excluded.region,role_family=excluded.role_family,last_seen=excluded.last_seen WHERE jobs.public_id=excluded.public_id",
    [json,pkg.date]);
   assert.equal(jobs.rowCount,batch.length,'WhatJobs job identity conflict');
   const adverts=await c.query(
    "INSERT INTO ontap_shadow.supplier_adverts(id,supplier_id,supplier_job_id,job_id,title,advertiser_name,location,apply_url,raw_payload,content_hash,first_seen,last_seen,availability) "+
    "SELECT r.aid,$2::bigint,r.provider_id,r.jid,r.title,r.company,r.location,r.apply_url,r.display,r.hash,$3::date,$3::date,'seen' FROM jsonb_to_recordset($1::jsonb) AS r(aid uuid,provider_id text,jid uuid,title text,company text,location text,apply_url text,display jsonb,hash text) "+
    "ON CONFLICT(supplier_id,supplier_job_id) DO UPDATE SET title=excluded.title,advertiser_name=excluded.advertiser_name,location=excluded.location,apply_url=excluded.apply_url,raw_payload=excluded.raw_payload,content_hash=excluded.content_hash,last_seen=excluded.last_seen,inactive_since=NULL,availability='seen' WHERE supplier_adverts.job_id=excluded.job_id",
    [json,supplier,pkg.date]);
   assert.equal(adverts.rowCount,batch.length,'WhatJobs advert identity conflict');
   await c.query('UPDATE ontap_shadow.jobs j SET preferred_advert_id=r.aid FROM jsonb_to_recordset($1::jsonb) AS r(jid uuid,aid uuid) WHERE j.id=r.jid AND (j.preferred_advert_id IS NULL OR j.preferred_advert_id=r.aid)',[json]);
   const appearances=await c.query(
    'INSERT INTO ontap_shadow.advert_appearances(advert_id,seen_on,supplier_id,feed_run_id,source_row_position,payload_sha256) '+
    'SELECT r.aid,$2::date,$3::bigint,$4::uuid,r.source_position,r.hash FROM jsonb_to_recordset($1::jsonb) AS r(aid uuid,source_position integer,hash text) '+
    'ON CONFLICT(advert_id,seen_on) DO UPDATE SET feed_run_id=EXCLUDED.feed_run_id,source_row_position=EXCLUDED.source_row_position,payload_sha256=EXCLUDED.payload_sha256',
    [json,pkg.date,supplier,runId]);
   assert.equal(appearances.rowCount,batch.length,'WhatJobs appearance count mismatch');
   const decisions=await c.query(
    "INSERT INTO ontap_shadow.selection_decisions(id,advert_id,feed_run_id,scope,decision,reason,rules_revision,evidence) "+
    "SELECT r.decision_id,r.aid,$2::uuid,'whatjobs_selected','include','Selected by governed WhatJobs trial policy',$3::text,r.evidence FROM jsonb_to_recordset($1::jsonb) AS r(decision_id uuid,aid uuid,evidence jsonb)",
    [json,runId,pkg.rulesRevision]);
   assert.equal(decisions.rowCount,batch.length,'WhatJobs selection decision count mismatch');
  }
  for(let i=0;i<duplicateDecisions.length;i+=1000){
   const batch=duplicateDecisions.slice(i,i+1000).map(d=>({provider_id:d.providerId,candidate_id:d.candidateId,matched_id:d.matchedId,matched_source:d.matchedSource,match_type:d.matchType,decision:d.decision,reason:d.reason,similarity_score:d.similarityScore}));
   const result=await c.query(
    'INSERT INTO ontap_shadow.whatjobs_duplicate_decisions(feed_run_id,provider_id,candidate_id,matched_id,matched_source,match_type,decision,reason,similarity_score) '+
    'SELECT $2::uuid,r.provider_id,r.candidate_id,r.matched_id,r.matched_source,r.match_type,r.decision,r.reason,r.similarity_score FROM jsonb_to_recordset($1::jsonb) AS r(provider_id text,candidate_id text,matched_id text,matched_source text,match_type text,decision text,reason text,similarity_score double precision)',
    [JSON.stringify(batch),runId]);
   assert.equal(result.rowCount,batch.length,'WhatJobs duplicate decision count mismatch');
  }
  await c.query("UPDATE ontap_shadow.feed_runs SET status='accepted',completed_at=now() WHERE id=$1",[runId]);
  const result=await readWhatJobs(c,pkg.date);equal(result.records,records);equal(result.duplicateDecisions,duplicateDecisions);
  if(production){
   const size=Number((await c.query('SELECT pg_database_size(current_database())::text bytes')).rows[0].bytes);
   assert.ok(size+64*1024*1024<=838860800,'Production storage reserve breached');
  }
  await c.query('COMMIT');return {replayed:false,...result};
 }catch(e){await c.query('ROLLBACK');throw e;}
}
// Preserve all incumbent rows and scope order. Existing JobG8 reader remains authority.
export async function composeFromDatabase(c,incumbent,{sourceHealthy,expectedRunId}){
 await guard(c);
 const primary=await readCurrentPublication(c);
 const original=structuredClone(incumbent);
 const byId=new Map(primary.records.map(r=>[r.public_id,r.raw_payload['/Job/ApplicationURL']]));
 assert.deepEqual(sort(new Set(Object.values(original).flat().filter(r=>r.source==='JobG8').map(r=>r.job_id))),sort(byId.keys()));
 for(const s of primary.scopes){
  assert.ok(Array.isArray(original[s.scope]));
  const j=original[s.scope].filter(r=>r.source==='JobG8');
  assert.deepEqual(j.map(r=>r.job_id),s.jobg8_ids);
  for(const r of j)assert.equal(r.apply_url,byId.get(r.job_id));
 }
 if(!sourceHealthy||!expectedRunId)return {outputs:original,isolated:true};
 try{
  const second=await readWhatJobs(c,primary.feedDate);
  assert.ok(second&&second.runId===expectedRunId);
  const occupied=new Set(Object.values(original).flat().map(r=>r.job_id));
  const out=structuredClone(original);
  for(const r of second.records){
   assert.ok(!occupied.has(r.publicId));
   for(const s of r.scopes){assert.ok(Object.hasOwn(out,s));out[s].push(structuredClone(r.display));}
   occupied.add(r.publicId);
  }
  const raw=Buffer.from(JSON.stringify(out));
  const compressed=gzipSync(raw);
  assert.equal(createHash('sha256').update(gunzipSync(compressed)).digest('hex'),createHash('sha256').update(raw).digest('hex'));
  for(const s of Object.keys(original))equal(out[s].slice(0,original[s].length),original[s]);
  return {outputs:out,isolated:false,compressedBytes:compressed.length};
 }catch{return {outputs:original,isolated:true};}
}
