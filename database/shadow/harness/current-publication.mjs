import assert from 'node:assert/strict';

export function safeSchema(schema){
 assert.ok(['ontap_shadow','pg_temp'].includes(schema),'Unexpected publication schema');
 return schema;
}
export async function readCurrentPublication(client,{schema='ontap_shadow'}={}){
 const s=safeSchema(schema);
 const receipt=(await client.query("SELECT feed_date::text AS date,to_jsonb(r)->>'feed_run_id' AS run_id,to_jsonb(r)->>'record_count' AS record_count FROM "+s+".daily_refresh_receipts r ORDER BY feed_date DESC LIMIT 1")).rows[0];
 assert.ok(receipt?.date,'No completed daily refresh receipt');
 const date=receipt.date;
 // Production receipts pin the exact accepted JobG8 run. Earlier same-day
 // appearances and selection decisions remain historical, not current.
 let activeRun=null;
 if(receipt.run_id){
  const runs=(await client.query("SELECT f.id FROM "+s+".feed_runs f JOIN "+s+".suppliers sup ON sup.id=f.supplier_id WHERE sup.code='jobg8' AND f.feed_date=$1::date AND f.status='accepted' AND f.diagnostics->>'production_run_id'=$2",[date,receipt.run_id])).rows;
  assert.equal(runs.length,1,'Missing or ambiguous accepted JobG8 receipt run');
  activeRun=runs[0].id;
 }
 const records=(await client.query(
  "SELECT j.public_id,'SELECTED'::text AS decision,a.raw_payload,aa.payload_sha256,aa.source_row_position "+
  "FROM "+s+".advert_appearances aa "+
  "JOIN "+s+".supplier_adverts a ON a.id=aa.advert_id AND a.supplier_id=aa.supplier_id "+
  "JOIN "+s+".jobs j ON j.id=a.job_id "+
  "JOIN "+s+".suppliers sup ON sup.id=aa.supplier_id "+
  "JOIN "+s+".selection_decisions d ON d.advert_id=aa.advert_id AND d.feed_run_id=aa.feed_run_id AND d.scope='daily_selected' "+
  "WHERE aa.seen_on=$1::date AND sup.code='jobg8' AND d.decision='include'"+(activeRun?" AND aa.feed_run_id=$2::uuid":"")+" ORDER BY j.public_id",activeRun?[date,activeRun]:[date])).rows;
 if(receipt.record_count!==null)assert.equal(records.length,Number(receipt.record_count),'Current receipt count differs from selected appearances');
 const scopes=(await client.query('SELECT scope,jobg8_ids FROM '+s+'.daily_publication_scopes WHERE feed_date=$1::date ORDER BY scope',[date])).rows;
 const ids=new Set(records.map(r=>r.public_id)),placed=new Set();
 for(const row of records){
  assert.ok(row.raw_payload,'Current selected master payload missing: '+row.public_id);
  assert.ok(row.payload_sha256,'Current appearance payload hash missing: '+row.public_id);
  assert.ok(Number.isInteger(row.source_row_position)&&row.source_row_position>0,'Current appearance feed position missing: '+row.public_id);
 }
 for(const scope of scopes){
  assert.ok(Array.isArray(scope.jobg8_ids));assert.equal(new Set(scope.jobg8_ids).size,scope.jobg8_ids.length);
  for(const id of scope.jobg8_ids){assert.ok(ids.has(id),'Scope includes a job outside latest selected set');placed.add(id);}
 }
 assert.deepEqual([...placed].sort(),[...ids].sort(),'Latest selected set and scope membership differ');
 return {feedDate:date,records,scopes};
}
