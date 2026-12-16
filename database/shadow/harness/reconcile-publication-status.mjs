import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import pg from 'pg';
import { pathToFileURL } from 'node:url';

// The verified source inventory, not the latest feed date, is authoritative.
export function publishedIds(source) {
  assert.equal(source.schemaVersion,1);
  assert.ok(source.scopeCount>=200);
  assert.equal(Object.keys(source.scopes).length,source.scopeCount);
  const rows=Object.values(source.scopes).flat();
  assert.equal(rows.length,source.rowCount);
  const ids=[...new Set(rows.filter(r=>r.source==='JobG8').map(r=>String(r.job_id||'')))].sort();
  assert.ok(ids.length>0 && ids.every(Boolean),'Missing verified JobG8 inventory');
  return ids;
}

export async function reconcile(client,ids) {
  await client.query('BEGIN');
  try {
    await client.query("SELECT pg_advisory_xact_lock(hashtext('ontap_shadow:selected-review-full-payload'))");
    const matched=await client.query("SELECT DISTINCT j.public_id FROM ontap_shadow.jobs j JOIN ontap_shadow.supplier_adverts a ON a.job_id=j.id JOIN ontap_shadow.suppliers s ON s.id=a.supplier_id WHERE s.code='jobg8' AND j.public_id=ANY($1::text[]) ORDER BY j.public_id",[ids]);
    assert.deepEqual(matched.rows.map(r=>r.public_id).sort(),ids,'Verified inventory is missing Neon master IDs');
    const changed=await client.query("UPDATE ontap_shadow.jobs j SET publication_status=CASE WHEN j.public_id=ANY($1::text[]) THEN 'published' ELSE 'withheld' END WHERE EXISTS (SELECT 1 FROM ontap_shadow.supplier_adverts a JOIN ontap_shadow.suppliers s ON s.id=a.supplier_id WHERE a.job_id=j.id AND s.code='jobg8') AND (j.public_id=ANY($1::text[]) OR j.publication_status='published') AND j.publication_status IS DISTINCT FROM CASE WHEN j.public_id=ANY($1::text[]) THEN 'published' ELSE 'withheld' END",[ids]);
    const readback=await client.query("SELECT DISTINCT j.public_id FROM ontap_shadow.jobs j JOIN ontap_shadow.supplier_adverts a ON a.job_id=j.id JOIN ontap_shadow.suppliers s ON s.id=a.supplier_id WHERE s.code='jobg8' AND j.publication_status='published' ORDER BY j.public_id");
    assert.deepEqual(readback.rows.map(r=>r.public_id).sort(),ids,'Publication status readback mismatch');
    await client.query('COMMIT');
    return {status:'passed',published:ids.length,changed:changed.rowCount};
  } catch(e) { await client.query('ROLLBACK'); throw e; }
}

export async function reconcileWhatJobs(client,source){
  const rows=Object.values(source.scopes).flat().filter(r=>r.source==='WhatJobs');
  const ids=[...new Set(rows.map(r=>String(r.job_id||'')))].sort();
  assert.ok(ids.every(id=>/^whatjobs-[0-9a-f]{64}$/.test(id)));
  await client.query('BEGIN');
  try{
    await client.query("SELECT pg_advisory_xact_lock(hashtext('ontap_shadow:whatjobs'))");
    const supplier=(await client.query("SELECT id FROM ontap_shadow.suppliers WHERE code='whatjobs'")).rows[0];
    if(!supplier){assert.equal(ids.length,0);await client.query('COMMIT');return {status:'not_enabled',published:0};}
    const matched=await client.query("SELECT DISTINCT j.public_id FROM ontap_shadow.jobs j JOIN ontap_shadow.supplier_adverts a ON a.job_id=j.id WHERE a.supplier_id=$1 AND j.public_id=ANY($2::text[]) ORDER BY j.public_id",[supplier.id,ids]);
    assert.deepEqual(matched.rows.map(r=>r.public_id).sort(),ids,'Verified WhatJobs inventory missing master IDs');
    const changed=await client.query("UPDATE ontap_shadow.jobs j SET publication_status=CASE WHEN j.public_id=ANY($2::text[]) THEN 'published' ELSE 'withheld' END WHERE EXISTS (SELECT 1 FROM ontap_shadow.supplier_adverts a WHERE a.job_id=j.id AND a.supplier_id=$1) AND (j.public_id=ANY($2::text[]) OR j.publication_status='published') AND j.publication_status IS DISTINCT FROM CASE WHEN j.public_id=ANY($2::text[]) THEN 'published' ELSE 'withheld' END",[supplier.id,ids]);
    const readback=await client.query("SELECT DISTINCT j.public_id FROM ontap_shadow.jobs j JOIN ontap_shadow.supplier_adverts a ON a.job_id=j.id WHERE a.supplier_id=$1 AND j.publication_status='published' ORDER BY j.public_id",[supplier.id]);
    assert.deepEqual(readback.rows.map(r=>r.public_id).sort(),ids);
    if(ids.length){
      const run=(await client.query("SELECT id FROM ontap_shadow.feed_runs WHERE supplier_id=$1 AND status='accepted' AND feed_key LIKE 'whatjobs-selected:%' ORDER BY feed_date DESC LIMIT 1",[supplier.id])).rows[0];
      assert.ok(run,'Missing accepted WhatJobs feed run');
      const runIds=(await client.query("SELECT DISTINCT j.public_id FROM ontap_shadow.selection_decisions d JOIN ontap_shadow.supplier_adverts a ON a.id=d.advert_id JOIN ontap_shadow.jobs j ON j.id=a.job_id WHERE d.feed_run_id=$1 AND d.scope='whatjobs_selected' AND d.decision='include' ORDER BY j.public_id",[run.id])).rows.map(r=>r.public_id).sort();
      assert.deepEqual(runIds,ids,'Verified WhatJobs set differs from accepted feed receipt');
      await client.query('UPDATE ontap_shadow.feed_runs SET published_count=$1 WHERE id=$2',[ids.length,run.id]);
    }
    await client.query('COMMIT');
    return {status:'passed',published:ids.length,changed:changed.rowCount};
  }catch(e){await client.query('ROLLBACK');throw e;}
}

async function main() {
  const sha=process.env.EXPECTED_SHA;
  assert.match(sha||'',/^[a-f0-9]{40}$/);
  const receipt=JSON.parse(await fs.readFile(process.env.READBACK_REPORT,'utf8'));
  assert.equal(receipt.vercelProductionDeployVerified,true);
  assert.equal(receipt.verifiedProductionSha,sha);
  const source=JSON.parse(await fs.readFile(process.env.ONTAP_PUBLISHER_SOURCE_PATH,'utf8'));
  const ids=publishedIds(source);
  const response=await fetch('https://www.ontapjobsearch.com/api/deployment-version?status='+process.env.GITHUB_RUN_ID,{cache:'no-store',headers:{'Cache-Control':'no-cache'}});
  assert.ok(response.ok);
  assert.equal((await response.json()).version,sha,'Live deployment changed');
  const url=new URL(process.env.ONTAP_NEON_PROD_DAILY_WRITE_URL);
  assert.equal(url.hostname,'ep-green-sunset-zaycl73a-pooler.c-2.eu-west-2.aws.neon.tech');
  assert.equal(url.pathname,'/neondb');
  assert.equal(decodeURIComponent(url.username),'ontap_prod_daily_writer');
  url.searchParams.set('sslmode','verify-full');
  const client=new pg.Client({connectionString:url.toString(),connectionTimeoutMillis:15000,statement_timeout:120000});
  await client.connect();
  try {
    const result=await reconcile(client,ids);
    receipt.publicationStatusReconciliation={...result,verifiedSha:sha};
    receipt.whatJobsPublicationStatus=await reconcileWhatJobs(client,source);
    await fs.writeFile(process.env.READBACK_REPORT,JSON.stringify(receipt,null,2)+'\n');
    console.log('ONTAP_PUBLICATION_STATUS '+JSON.stringify(result));
  } finally { await client.end(); }
}
if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href) await main();
