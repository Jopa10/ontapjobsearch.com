import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import pg from 'pg';
import {contentHash} from './importer.mjs';
import {guardDailyReceipt} from './daily-recovery-policy.mjs';
import {upsertSelectedMaster,readMasterAppearance} from './daily-master-snapshot.mjs';
import {readCurrentPublication} from './current-publication.mjs';
import {writeWhatJobs,readWhatJobs} from './whatjobs-trial-writer.mjs';

const date='2026-12-19',scope='admin_service:London';
const c=new pg.Client({host:'127.0.0.1',port:5432,user:'preview',password:'local-fixture-only',database:'preview'});
const id=ref=>'whatjobs-'+createHash('sha256').update(ref).digest('hex');
const job=(public_id,index)=>{const raw_payload={'/Job/Position':'Office Administrator','/Job/AdvertiserName':'Fixture Employer','/Job/Location':'London','/Job/Description':'Fixture office job','/Job/ApplicationURL':'https://example.com/'+public_id};return {public_id,decision:'SELECTED',raw_payload,payload_sha256:contentHash(raw_payload),source_row_position:index+1};};
const snapshot=(run,ids)=>({feedDate:date,archiveSha256:'a'.repeat(64),productionWorkflowRunId:run,productionRunCommit:'b'.repeat(40),productionAppCommit:'c'.repeat(40),rawFeedJobNodes:5000,selectedIds:ids.length,records:ids.map(job)});
async function writePrimary(run,ids,{recoveryRunId=null,fail=false}={}){
 const s=snapshot(run,ids),scopes=[{scope,jobg8Ids:ids}],stateSha=contentHash({records:s.records,scopes}),source={payloadPackageSha256:contentHash(s)};
 await c.query('BEGIN');
 try{
  await c.query("SELECT pg_advisory_xact_lock(hashtext('ontap_shadow:jobg8'))");
  const previous=await guardDailyReceipt(c,{snapshot:s,stateSha,recoveryRunId});
  const result=await upsertSelectedMaster(c,{snapshot:s,scopes,source,recoveryRunId,supersedesRunId:previous});
  assert.deepEqual((await readMasterAppearance(c,date,result.feedRunId)).map(r=>r.public_id),[...ids].sort());
  await c.query('INSERT INTO ontap_shadow.daily_publication_scopes VALUES($1,$2,$3) ON CONFLICT(feed_date,scope) DO UPDATE SET jobg8_ids=EXCLUDED.jobg8_ids',[date,scope,JSON.stringify(ids)]);
  await c.query('INSERT INTO ontap_shadow.daily_refresh_receipts(feed_date,production_commit,feed_run_id,record_count,state_sha256) VALUES($1,$2,$3,$4,$5) ON CONFLICT(feed_date) DO UPDATE SET feed_run_id=EXCLUDED.feed_run_id,record_count=EXCLUDED.record_count,state_sha256=EXCLUDED.state_sha256',[date,s.productionAppCommit,run,ids.length,stateSha]);
  assert.deepEqual((await readCurrentPublication(c)).records.map(r=>r.public_id),[...ids].sort());
  if(fail)throw new Error('Injected rollback before commit');
  await c.query('COMMIT');
  return result;
 }catch(e){await c.query('ROLLBACK');throw e;}
}
const record=(ref,position)=>({providerId:ref,publicId:id(ref),position,scopes:[scope],display:{job_id:id(ref),source:'WhatJobs',title:'Accounts Assistant',company:'Fixture Employer '+ref,location:'London',description:'Office accounts fixture',apply_url:'https://example.com/'+ref,posted_date:date,region:'London',category:'Finance / Accounts'}});
const dup=ref=>({providerId:ref,candidateId:id(ref),matchedId:'jobg8-a',matchedSource:'JobG8',matchType:'exact_content',decision:'held',reason:'exact_content_held',similarityScore:null});
const pkg=(refs,duplicate='duplicate-a')=>({date,sourceHealthy:true,receivedCount:5000,limit:250,rulesRevision:'fixture',records:refs.map((r,i)=>record(r,i+1)),duplicateDecisions:[dup(duplicate)]});
async function writeSecondary(p,recoveryRunId=null){
 return writeWhatJobs(c,p,new Set([scope]),{expectedPrimaryHash:contentHash(await readCurrentPublication(c)),recoveryRunId});
}
await c.connect();
try{
 const initial=await writePrimary(100,['jobg8-a','jobg8-b']);
 await writePrimary(100,['jobg8-a','jobg8-b']);
 await assert.rejects(writePrimary(100,['jobg8-a']),/Changed package for the same/);
 await assert.rejects(writePrimary(101,['jobg8-b','jobg8-c']),/manual recovery/);
 await assert.rejects(writePrimary(101,['jobg8-b','jobg8-c'],{recoveryRunId:'99'}),/does not match/);
 assert.deepEqual((await readCurrentPublication(c)).records.map(r=>r.public_id),['jobg8-a','jobg8-b']);
 const first=await writeSecondary(pkg(['first','retained']));
 assert.equal((await writeSecondary(pkg(['first','retained']))).replayed,true);
 await assert.rejects(writeSecondary(pkg(['retained','new'])),/manual recovery/);
 await assert.rejects(writePrimary(101,['jobg8-b','jobg8-c'],{recoveryRunId:'101',fail:true}),/Injected rollback/);
 assert.deepEqual((await readCurrentPublication(c)).records.map(r=>r.public_id),['jobg8-a','jobg8-b']);
 const next=await writePrimary(101,['jobg8-b','jobg8-c'],{recoveryRunId:'101'});
 assert.notEqual(initial.feedRunId,next.feedRunId);
 assert.deepEqual((await readCurrentPublication(c)).records.map(r=>r.public_id),['jobg8-b','jobg8-c']);
 assert.equal((await c.query('SELECT count(*)::int n FROM ontap_shadow.selection_decisions WHERE feed_run_id=$1',[initial.feedRunId])).rows[0].n,2);
 await assert.rejects(writePrimary(100,['jobg8-a','jobg8-b'],{recoveryRunId:'100'}),/Stale recovery/);
 await assert.rejects(writeSecondary(pkg(['retained','new']),'100'),/does not match/);
 // Exercise a real SQL error after the original supplier receipt was superseded.
 await c.query(`CREATE FUNCTION ontap_shadow.fail_recovery_fixture() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN IF NEW.status='accepted' AND NEW.diagnostics->>'recoveryRunId'='101' THEN RAISE EXCEPTION 'Injected supplier rollback'; END IF; RETURN NEW; END $$`);
 await c.query('CREATE TRIGGER recovery_fixture BEFORE UPDATE ON ontap_shadow.feed_runs FOR EACH ROW EXECUTE FUNCTION ontap_shadow.fail_recovery_fixture()');
 await assert.rejects(writeSecondary(pkg(['retained','new'],'duplicate-b'),'101'),/Injected supplier rollback/);
 assert.deepEqual((await readWhatJobs(c,date)).records,first.records);
 await c.query('DROP TRIGGER recovery_fixture ON ontap_shadow.feed_runs');
 const replaced=await writeSecondary(pkg(['retained','new'],'duplicate-b'),'101');
 assert.notEqual(replaced.runId,first.runId);
 assert.deepEqual(replaced.records.map(r=>r.providerId),['retained','new']);
 assert.deepEqual((await readWhatJobs(c,date)).duplicateDecisions,[dup('duplicate-b')]);
 assert.equal((await c.query('SELECT count(*)::int n FROM ontap_shadow.whatjobs_duplicate_decisions WHERE feed_run_id=$1',[first.runId])).rows[0].n,1);
 assert.equal((await writeSecondary(pkg(['retained','new'],'duplicate-b'),'101')).replayed,true);
 await assert.rejects(writeSecondary(pkg(['new'],'duplicate-c'),'101'),/already used or stale/);
 await assert.rejects(writeSecondary(pkg(['new'],'duplicate-c')),/manual recovery/);
 assert.deepEqual((await readWhatJobs(c,date)).records,replaced.records);
 assert.deepEqual((await readCurrentPublication(c)).records.map(r=>r.public_id),['jobg8-b','jobg8-c']);
 console.log('RECOVERY_PASS: both suppliers: additions, removals, idempotent retry, old run rejection, full transaction rollback, retained historic decisions and exact current receipts');
}finally{await c.end();}
