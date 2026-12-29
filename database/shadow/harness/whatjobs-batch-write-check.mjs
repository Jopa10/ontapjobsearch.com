// Local PostgreSQL only. The optional dated decision-ledger fixture supplies
// actual title, employer, location, pay, dates, position and duplicate evidence;
// irreversible supplier references, descriptions and Apply links are test surrogates.
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import {createHash} from 'node:crypto';
import pg from 'pg';
import {writeWhatJobs,readWhatJobs,commercialAdvertiserExcluded} from './whatjobs-trial-writer.mjs';
import {readCurrentPublication} from './current-publication.mjs';
import {stableId} from './importer.mjs';
const date='2026-12-29',nextDate='2026-12-30';
const scope='admin_service:London',scopes=new Set([scope,'finance_accounts:London']);
const id=ref=>'whatjobs-'+createHash('sha256').update(ref).digest('hex');
const fixturePath=process.argv[2];
const synthetic={
 receivedCount:29186,
 records:Array.from({length:500},(_,i)=>({stable_id:'record-'+i,source_row:String(i+1),title:'Accounts Assistant',advertiser:i<40?'Fixture Employer':'WhatJobs Direct',location:'London',region:'London',posted_date:date,salary_min:'28000',salary_max:'30000',salary_period:'annual',accepted_families:'Finance / Accounts'})),
 duplicates:Array.from({length:3782},(_,i)=>({stable_id:'duplicate-'+i,advertiser:i<5?'Fixture Employer':'WhatJobs Direct',matched_id:'fixture-match-'+i,matched_source:'WhatJobs',match_reason:i===0?'same_supplier_template_held':i<5?'exact_content_held':'possible_factual_match_held',similarity_score:i===0?'0.99':''}))
};
const fixture=fixturePath?JSON.parse(await fs.readFile(fixturePath,'utf8')):synthetic;
assert.equal(fixture.receivedCount,29186);
assert.equal(fixture.records.length,500);assert.equal(fixture.duplicates.length,3782);
const clean=fixture.records.filter(r=>!commercialAdvertiserExcluded(r.advertiser));
const cleanDup=fixture.duplicates.filter(r=>!commercialAdvertiserExcluded(r.advertiser));
assert.equal(clean.length,40);assert.equal(cleanDup.length,5);
function record(r,substituteExcluded=false){
 const providerId='batch-fixture-'+r.stable_id,publicId=id(providerId);
 return {providerId,publicId,position:Number(r.source_row),scopes:[scope,...(Number(r.source_row)%2===0?['finance_accounts:London']:[])],display:{
  job_id:publicId,source:'WhatJobs',title:r.title,company:substituteExcluded&&commercialAdvertiserExcluded(r.advertiser)?'Isolated workload fixture':r.advertiser,location:r.location||'London',region:r.region||'London',category:r.accepted_families||'Finance / Accounts',
  description:'Test-only description. '.repeat(140),apply_url:'https://example.invalid/'+publicId,posted_date:r.posted_date||'',salary_min:r.salary_min||'',salary_max:r.salary_max||'',salary_period:r.salary_period||''
 }};
}
function duplicate(r){
 const providerId='batch-fixture-'+r.stable_id,reason=r.match_reason;
 const matchType=reason==='possible_factual_match_held'?'factual':reason==='exact_content_held'?'exact_content':'similarity';
 return {providerId,candidateId:id(providerId),matchedId:r.matched_id,matchedSource:r.matched_source,matchType,decision:'held',reason,similarityScore:matchType==='similarity'?Number(r.similarity_score):null};
}
const original={date,sourceHealthy:true,receivedCount:fixture.receivedCount,limit:500,rulesRevision:'batch-fixture',records:fixture.records.map(r=>record(r)),duplicateDecisions:fixture.duplicates.map(duplicate)};
const stress={...original,records:fixture.records.map(r=>record(r,true))};
const filtered={...original,date:nextDate,records:clean.map(r=>record(r)),duplicateDecisions:cleanDup.map(duplicate)};
const byPosition=rs=>[...rs].sort((a,b)=>a.position-b.position);
const byCandidate=rs=>[...rs].sort((a,b)=>a.candidateId.localeCompare(b.candidateId));
const c=new pg.Client({host:'127.0.0.1',port:5432,user:'preview',password:'local-fixture-only',database:'preview'});
await c.connect();
try{
 const incumbent=await readCurrentPublication(c);
 const counts=async()=> (await c.query(`SELECT
  (SELECT count(*)::int FROM ontap_shadow.feed_runs) runs,
  (SELECT count(*)::int FROM ontap_shadow.jobs) jobs,
  (SELECT count(*)::int FROM ontap_shadow.supplier_adverts) adverts,
  (SELECT count(*)::int FROM ontap_shadow.advert_appearances) appearances,
  (SELECT count(*)::int FROM ontap_shadow.selection_decisions) selections,
  (SELECT count(*)::int FROM ontap_shadow.whatjobs_duplicate_decisions) duplicates`)).rows[0];
 const before=await counts();
 // Real excluded cohort must still fail closed at the database boundary.
 await assert.rejects(writeWhatJobs(c,original,scopes),/Commercially excluded advertiser/);
 assert.deepEqual(await counts(),before);
 // Force failure in the fourth duplicate batch, after all vacancy batches.
 await c.query("SELECT set_config('ontap.batch_fixture_fail',$1,false)",[byCandidate(stress.duplicateDecisions).at(-1).candidateId]);
 await c.query(`CREATE FUNCTION ontap_shadow.fail_batch_fixture() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN IF NEW.candidate_id=current_setting('ontap.batch_fixture_fail',true) THEN RAISE EXCEPTION 'Injected late batch failure'; END IF; RETURN NEW; END $$`);
 await c.query('CREATE TRIGGER fail_batch_fixture BEFORE INSERT ON ontap_shadow.whatjobs_duplicate_decisions FOR EACH ROW EXECUTE FUNCTION ontap_shadow.fail_batch_fixture()');
 await assert.rejects(writeWhatJobs(c,stress,scopes),/Injected late batch failure/);
 assert.deepEqual(await counts(),before);assert.equal(await readWhatJobs(c,date),null);
 await c.query('DROP TRIGGER fail_batch_fixture ON ontap_shadow.whatjobs_duplicate_decisions');
 const queryCount={all:0,batched:0};
 const counted={query:(...args)=>{queryCount.all++;if(String(args[0]).includes('jsonb_to_recordset'))queryCount.batched++;return c.query(...args);}};
 const started=performance.now();
 const large=await writeWhatJobs(counted,stress,scopes);
 const elapsed=(performance.now()-started).toFixed(1);
 assert.equal(queryCount.batched,16);assert.ok(queryCount.all<40);
 assert.deepEqual(large.records,byPosition(stress.records));assert.deepEqual(large.duplicateDecisions,byCandidate(stress.duplicateDecisions));
 assert.deepEqual(await readWhatJobs(c,date),{date,runId:large.runId,records:large.records,duplicateDecisions:large.duplicateDecisions});
 assert.equal((await writeWhatJobs(c,stress,scopes)).replayed,true);
 assert.deepEqual(await readCurrentPublication(c),incumbent);
 console.log('WHATJOBS_BATCH_STRESS_PASS',JSON.stringify({fixture:fixturePath?'2026-12-29 actual decision ledger (test-only references, descriptions, URLs and excluded-employer substitution)':'synthetic regression',records:large.records.length,duplicates:large.duplicateDecisions.length,previousDataRequests:500*6+3782,batchDataRequests:queryCount.batched,totalRequests:queryCount.all,elapsedMs:Number(elapsed),lateBatchRollback:true,exactRetry:true}));
 // A next-day permitted subset exercises updates of existing identities.
 const retained=filtered.records[0],jid=stableId('job:whatjobs:'+retained.providerId),aid=stableId('advert:whatjobs:'+retained.providerId);
 await c.query("UPDATE ontap_shadow.jobs SET publication_status='published' WHERE id=$1",[jid]);
 await c.query("UPDATE ontap_shadow.supplier_adverts SET availability='missing',inactive_since=$2::date WHERE id=$1",[aid,date]);
 const beforeSmall=await counts();
 // The batched check must reject an existing provider/public-ID inconsistency.
 await c.query("UPDATE ontap_shadow.jobs SET public_id='batch-fixture-conflicting-public-id' WHERE id=$1",[jid]);
 await assert.rejects(writeWhatJobs(c,filtered,scopes));
 assert.deepEqual(await counts(),beforeSmall);
 assert.equal(await readWhatJobs(c,nextDate),null);
 await c.query('UPDATE ontap_shadow.jobs SET public_id=$2 WHERE id=$1',[jid,retained.publicId]);
 const smallCount={all:0,batched:0};const smallClient={query:(...args)=>{smallCount.all++;if(String(args[0]).includes('jsonb_to_recordset'))smallCount.batched++;return c.query(...args);}};
 const startSmall=performance.now();
 const small=await writeWhatJobs(smallClient,filtered,scopes);
 const smallElapsed=(performance.now()-startSmall).toFixed(1);
 assert.equal(smallCount.batched,7);assert.deepEqual(small.records,byPosition(filtered.records));assert.deepEqual(small.duplicateDecisions,byCandidate(filtered.duplicateDecisions));
 const preserved=(await c.query("SELECT j.publication_status,j.preferred_advert_id,j.first_seen::text first_seen,j.last_seen::text last_seen,a.availability,a.inactive_since FROM ontap_shadow.jobs j JOIN ontap_shadow.supplier_adverts a ON a.job_id=j.id WHERE j.id=$1",[jid])).rows[0];
 assert.deepEqual(preserved,{publication_status:'published',preferred_advert_id:aid,first_seen:date,last_seen:nextDate,availability:'seen',inactive_since:null});
 assert.deepEqual(await readCurrentPublication(c),incumbent);
 console.log('WHATJOBS_BATCH_FILTERED_PASS',JSON.stringify({records:small.records.length,duplicates:small.duplicateDecisions.length,batchDataRequests:smallCount.batched,totalRequests:smallCount.all,elapsedMs:Number(smallElapsed),identityCollisionRollback:true,incumbentPreserved:true}));
}finally{await c.end();}
