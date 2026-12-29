import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import {Readable} from 'node:stream';
import {pipeline} from 'node:stream/promises';
import {createHash} from 'node:crypto';
import pg from 'pg';
import {from as copyFrom} from 'pg-copy-streams';
import {contentHash,stableId} from './importer.mjs';
import {upsertSelectedMaster} from './daily-master-snapshot.mjs';
import {guardDailyReceipt} from './daily-recovery-policy.mjs';
import {readCurrentPublication} from './current-publication.mjs';
import {writeWhatJobs} from './whatjobs-trial-writer.mjs';
const day1='2026-12-28',day2='2026-12-29',day3='2026-12-30',scope='admin_service:London';
const dirname=new URL('.',import.meta.url);
const master=await fs.readFile(new URL('daily-master-snapshot.mjs',dirname),'utf8');
const secondary=await fs.readFile(new URL('whatjobs-trial-writer.mjs',dirname),'utf8');
const types=new Map();
for(const src of [master,secondary]) for(const m of src.matchAll(/jsonb_to_recordset\(\$1::jsonb\) AS r\(([^)]+)\)/g)){
 for(const decl of m[1].split(',')){
  const [key,...rest]=decl.trim().split(/\s+/);const type=rest.join(' ');
  if(types.has(key))assert.equal(types.get(key),type,key);types.set(key,type);
 }
}
// Test-only adaptation: keep original SQL/upsert predicates, identity
// checks and readback; stage complete input once for each logical set.
let copyMaster=master.replace('i+=250','i+=rows.length').replace('rows.slice(i,i+250)','rows.slice(i,i+rows.length)').replace('const json=JSON.stringify(batch);',"const json=JSON.stringify(batch.map(r=>({...r,id:stableId('daily-selected:'+runId+':'+r.advert_id)})));");
let projections=0;
copyMaster=copyMaster.replace(/JSON\.stringify\(batch\.map\(r=>\(\{[^\n]+?\}\)\)\)/g,(m)=>{if(m.includes('...r,id:'))return m;projections++;return 'json';});
assert.equal(projections,3);
const copySecondary=secondary.replace('i+=250','i+=records.length').replace('records.slice(i,i+250)','records.slice(i,i+records.length)').replace('i+=1000','i+=duplicateDecisions.length').replace('duplicateDecisions.slice(i,i+1000)','duplicateDecisions.slice(i,i+duplicateDecisions.length)');
const a=new URL('bench-copy-master.generated.mjs',dirname),b=new URL('bench-copy-secondary.generated.mjs',dirname);
await fs.writeFile(a,copyMaster);await fs.writeFile(b,copySecondary);
const {upsertSelectedMaster:copyPrimary}=await import(a.href);
const {writeWhatJobs:copyWhatJobs}=await import(b.href);
const c=new pg.Client({host:'127.0.0.1',port:5432,user:'preview',password:'local-fixture-only',database:'preview'});
await c.connect();
assert.equal((await c.query('select current_database() db')).rows[0].db,'preview');
const initial=await fs.readFile(new URL('../001_initial.sql',dirname),'utf8');
const dupDDL=await fs.readFile(new URL('../007_whatjobs_duplicate_decisions.sql',dirname),'utf8');
const csv=(v,t)=>{if(v===undefined||v===null)return '';const s=t==='jsonb'?JSON.stringify(v):String(v);return '"'+s.replaceAll('"','""')+'"';};
function wrap(mode){
 let prev=null;let calls=0;let copies=0;let data=0;let bytes=0;
 return {stats:()=>({calls,copies,data,bytes}),async query(sql,params){
   const m=sql.match(/jsonb_to_recordset\(\$1::jsonb\) AS r\(([^)]+)\)/);
   if(!m){calls++;if(/^(COMMIT|ROLLBACK)$/i.test(sql))prev=null;return c.query(sql,params);}
   data++;
   if(mode==='json'){calls++;bytes+=Buffer.byteLength(params[0]);return c.query(sql,params);}
   if(prev!==params[0]){
     const rows=JSON.parse(params[0]);assert.ok(rows.length);
     const keys=Object.keys(rows[0]).filter(k=>types.has(k));
     if(prev!==null){calls++;await c.query('DROP TABLE pg_temp.bench_incoming');}
     calls++;await c.query('CREATE TEMP TABLE bench_incoming ('+keys.map(k=>k+' '+types.get(k)).join(',')+') ON COMMIT DROP');
     const chunks=function*(){for(const row of rows){const line=keys.map(k=>csv(row[k],types.get(k))).join(',')+'\n';bytes+=Buffer.byteLength(line);yield line;}};
     copies++;calls++;await pipeline(Readable.from(chunks()),c.query(copyFrom('COPY bench_incoming ('+keys.join(',')+') FROM STDIN WITH (FORMAT csv)')));
     prev=params[0];
   }
   const cols=m[1].split(',').map(x=>x.trim().split(/\s+/)[0]);
   const replaced=sql.replace(m[0],'(SELECT '+cols.join(',')+' FROM pg_temp.bench_incoming WHERE $1::text IS NOT NULL) AS r');
   calls++;return c.query(replaced,['staged',...params.slice(1)]);
 }};
}
const id=ref=>'whatjobs-'+createHash('sha256').update(ref).digest('hex');
const description=(i,rev)=>Array.from({length:70+i%45},(_,n)=>'Office accounts vacancy '+createHash('sha256').update(i+':'+rev+':'+n).digest('hex').slice(0,24)).join(' ');
function make(day,idx,n){
 const ids=Array.from({length:n},(_,i)=>'jobg8-'+(i+(idx?Math.floor(n/10):0)));
 const rec=ids.map((public_id,i)=>{const number=Number(public_id.slice(6));const raw_payload={'/Job/Position':number%2?'Accounts Assistant':'Office Administrator','/Job/AdvertiserName':'Fixture Employer '+number%155,'/Job/Location':'London','/Job/Description':description(number,idx&&number%7===0?1:0),'/Job/ApplicationURL':'https://example.invalid/'+public_id,'/Job/SalaryMinimum':'28000','/Job/SalaryMaximum':'32000','/Job/SalaryPeriod':'annual'};return {public_id,decision:'SELECTED',raw_payload,payload_sha256:contentHash(raw_payload),source_row_position:i+1};});
 const snapshot={feedDate:day,archiveSha256:'a'.repeat(64),productionWorkflowRunId:100+idx,productionRunCommit:'b'.repeat(40),productionAppCommit:'c'.repeat(40),rawFeedJobNodes:50000,selectedIds:ids.length,records:rec};
 const scopes=[{scope,jobg8Ids:ids}];
 const records=Array.from({length:500},(_,i)=>{const j=i+(idx?100:0),providerId='wj-'+j,publicId=id(providerId);return {providerId,publicId,position:i+1,scopes:[scope],display:{job_id:publicId,source:'WhatJobs',title:'Accounts Assistant',company:'Fixture Employer '+j%70,location:'London',region:'London',category:'Finance / Accounts',description:description(j,idx&&j%7===0?1:0),apply_url:'https://example.invalid/'+publicId,posted_date:day,salary_min:'28000',salary_max:'30000',salary_period:'annual'}};});
 const duplicateDecisions=Array.from({length:3782},(_,i)=>{const providerId='duplicate-'+i;return {providerId,candidateId:id(providerId),matchedId:ids[i%ids.length],matchedSource:'JobG8',matchType:'exact_content',decision:'held',reason:'exact_content_held',similarityScore:null};});
 return {snapshot,scopes,source:{payloadPackageSha256:contentHash(snapshot)},package:{date:day,sourceHealthy:true,receivedCount:29186,limit:500,rulesRevision:'fixture',records,duplicateDecisions}};
}
async function reset(){
 await c.query('DROP SCHEMA IF EXISTS ontap_shadow CASCADE');await c.query(initial);await c.query(dupDDL);
 await c.query('CREATE TABLE ontap_shadow.daily_publication_scopes(feed_date date NOT NULL,scope text NOT NULL,jobg8_ids jsonb NOT NULL,PRIMARY KEY(feed_date,scope)); CREATE TABLE ontap_shadow.daily_refresh_receipts(feed_date date PRIMARY KEY,production_commit text NOT NULL,feed_run_id bigint NOT NULL,record_count integer NOT NULL,state_sha256 text NOT NULL,completed_at timestamptz NOT NULL DEFAULT now())');
}
async function primary(mode,f,fail=false){
 const w=wrap(mode); const start=performance.now();await w.query('BEGIN');
 try{await w.query("SELECT pg_advisory_xact_lock(hashtext('ontap_shadow:jobg8'))");
 const stateSha=contentHash({records:f.snapshot.records,scopes:f.scopes});
 await guardDailyReceipt(w,{snapshot:f.snapshot,stateSha});
 const result=await (mode==='json'?upsertSelectedMaster:copyPrimary)(w,f);
 await w.query('INSERT INTO ontap_shadow.daily_publication_scopes VALUES($1,$2,$3) ON CONFLICT(feed_date,scope) DO UPDATE SET jobg8_ids=EXCLUDED.jobg8_ids',[f.snapshot.feedDate,scope,JSON.stringify(f.scopes[0].jobg8Ids)]);
 await w.query('INSERT INTO ontap_shadow.daily_refresh_receipts(feed_date,production_commit,feed_run_id,record_count,state_sha256) VALUES($1,$2,$3,$4,$5) ON CONFLICT(feed_date) DO UPDATE SET feed_run_id=EXCLUDED.feed_run_id,record_count=EXCLUDED.record_count,state_sha256=EXCLUDED.state_sha256',[f.snapshot.feedDate,f.snapshot.productionAppCommit,f.snapshot.productionWorkflowRunId,f.snapshot.selectedIds,contentHash({records:f.snapshot.records,scopes:f.scopes})]);
 if(fail)throw new Error('injected late failure');await w.query('COMMIT');
 assert.equal(result.appearanceRows,f.snapshot.selectedIds);return {ms:Math.round(performance.now()-start),...w.stats()};
 }catch(e){await w.query('ROLLBACK');throw e;}
}
async function wj(mode,f){const w=wrap(mode),start=performance.now();const result=await (mode==='json'?writeWhatJobs:copyWhatJobs)(w,f.package,new Set([scope]),{expectedPrimaryHash:contentHash(await readCurrentPublication(w))});assert.equal(result.records.length,500);assert.equal(result.duplicateDecisions.length,3782);return {ms:Math.round(performance.now()-start),...w.stats(),replayed:result.replayed};}
async function checksum(){
 const v={};
 for(const table of ['suppliers','jobs','supplier_adverts','feed_runs','advert_appearances','selection_decisions','whatjobs_duplicate_decisions','daily_publication_scopes','daily_refresh_receipts']){
  const r=(await c.query("SELECT count(*)::int n,md5(string_agg(j::text,',' ORDER BY j::text)) AS hash FROM (SELECT to_jsonb(x)-ARRAY['created_at','started_at','completed_at'] AS j FROM ontap_shadow."+table+" x) s")).rows[0];
  v[table]=r;
 }return v;
}
try{
 for(const n of [4000,10000]){
  const f1=make(day1,0,n),f2=make(day2,1,n),f3=make(day3,2,n);let expected;
  for(let rep=0;rep<3;rep++){
   for(const mode of (rep%2?['copy','json']:['json','copy'])){
    await reset();
    const seed=await primary(mode,f1),seedW=await wj(mode,f1);
    const jobg8=await primary(mode,f2),whatjobs=await wj(mode,f2);
    const state=await checksum();if(!expected)expected=state;else assert.deepEqual(state,expected);
    assert.equal((await wj(mode,f2)).replayed,true);
    assert.deepEqual(await checksum(),state);
    if(rep===0){
     await assert.rejects(primary(mode,f3,true),/injected late failure/);assert.deepEqual(await checksum(),state);
     await primary(mode,f3);const beforeWjFailure=await checksum();
     await c.query("CREATE FUNCTION ontap_shadow.bench_failure() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN RAISE EXCEPTION 'injected duplicate failure'; END $$; CREATE TRIGGER bench_failure BEFORE INSERT ON ontap_shadow.whatjobs_duplicate_decisions FOR EACH ROW EXECUTE FUNCTION ontap_shadow.bench_failure()");
     await assert.rejects(wj(mode,f3),/injected duplicate failure/);assert.deepEqual(await checksum(),beforeWjFailure);
    }
    console.log('BENCH_RESULT '+JSON.stringify({n,rep,mode,seed,seedW,jobg8,whatjobs,parity:true,replay:true,rollbackChecked:rep===0}));
   }
  }
 }
 console.log('BENCH_PASS');
}finally{await c.end();}
