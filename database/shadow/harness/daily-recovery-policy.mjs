import assert from 'node:assert/strict';

const validRunId=id=>typeof id==='string'&&/^[1-9][0-9]*$/.test(id);
export function checkRecoveryRunId(id,expected){
 if(!id)return null;
 assert.ok(validRunId(String(id)),'Invalid recovery run ID');
 assert.equal(String(id),String(expected),'Recovery authorisation does not match JobG8 run');
 return String(id);
}

// Require a newer explicitly authorised run for a different same-day master.
// Exact retries of the current run remain idempotent; stale runs cannot roll it back.
export async function guardDailyReceipt(c,{snapshot,stateSha,recoveryRunId=null}){
 const current=(await c.query('SELECT feed_date::text AS date,feed_run_id::text AS run_id,state_sha256 FROM ontap_shadow.daily_refresh_receipts ORDER BY feed_date DESC LIMIT 1')).rows[0];
 const next=String(snapshot.productionWorkflowRunId);
 assert.ok(validRunId(next));
 const recovery=checkRecoveryRunId(recoveryRunId,next);
 if(!current)return null;
 assert.ok(snapshot.feedDate>=current.date,'Out-of-order JobG8 snapshot');
 if(snapshot.feedDate!==current.date)return null;
 if(next===current.run_id){assert.equal(stateSha,current.state_sha256,'Changed package for the same JobG8 run');return null;}
 assert.ok(recovery,'Changed same-day JobG8 package requires manual recovery');
 assert.ok(BigInt(next)>BigInt(current.run_id),'Stale recovery cannot replace a newer JobG8 run');
 return current.run_id;
}
export async function requireCurrentRecovery(c,date,recoveryRunId){
 if(!recoveryRunId)return null;
 const current=(await c.query('SELECT feed_run_id::text AS run_id FROM ontap_shadow.daily_refresh_receipts WHERE feed_date=$1::date',[date])).rows[0];
 assert.ok(current,'Missing JobG8 recovery receipt');
 return checkRecoveryRunId(recoveryRunId,current.run_id);
}
