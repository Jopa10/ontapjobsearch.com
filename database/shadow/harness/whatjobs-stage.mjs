import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import pg from 'pg';
import {contentHash} from './importer.mjs';
import {readCurrentPublication} from './current-publication.mjs';
import {writeWhatJobs} from './whatjobs-trial-writer.mjs';
import {requireCurrentRecovery} from './daily-recovery-policy.mjs';
const [stage,primaryPath,packagePath,outputPath]=process.argv.slice(2);
assert.ok(['read','write'].includes(stage)&&primaryPath);
const production=process.env.WHATJOBS_PRODUCTION==='true';
const recoveryRunId=process.env.WHATJOBS_RECOVERY_RUN_ID||null;
if(production&&recoveryRunId)assert.equal(process.env.GITHUB_EVENT_NAME,'workflow_run');
const londonDay=()=>new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/London',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date());
let c;
if(production){
 assert.equal(process.env.GITHUB_REF,'refs/heads/main');
 assert.equal(process.env.ONTAP_WHATJOBS_TRIAL_ENABLED,'true');
 assert.equal(process.env.WHATJOBS_CONFIRM,'STAGE_WHATJOBS');
 const utc=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/London',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).format(new Date());
 assert.ok(utc>='07:30','Before daily publication window');
 const url=new URL(process.env.ONTAP_NEON_PROD_DAILY_WRITE_URL);
 assert.equal(url.hostname,'ep-green-sunset-zaycl73a-pooler.c-2.eu-west-2.aws.neon.tech');
 assert.equal(url.pathname,'/neondb');assert.equal(decodeURIComponent(url.username),'ontap_prod_daily_writer');
 assert.ok(['require','verify-full'].includes(url.searchParams.get('sslmode')));
 url.searchParams.set('sslmode','verify-full');
 c=new pg.Client({connectionString:url.toString(),connectionTimeoutMillis:15000,statement_timeout:120000,application_name:'ontap-whatjobs-stage'});
}else{
 c=new pg.Client({host:'127.0.0.1',port:5432,user:'preview',password:'local-fixture-only',database:'preview'});
}
await c.connect();
try{
 const ident=(await c.query('SELECT current_database() db,current_user role')).rows[0];
 assert.equal(ident.db,production?'neondb':'preview');assert.equal(ident.role,production?'ontap_prod_daily_writer':'preview');
 if(production)assert.equal(c.connection?.stream?.encrypted,true);
 if(stage==='read'){
  await c.query('BEGIN READ ONLY');
  const primary=await readCurrentPublication(c);
  assert.equal(primary.feedDate,londonDay(),'JobG8 master is not from today');
  await requireCurrentRecovery(c,primary.feedDate,recoveryRunId);
  await c.query('COMMIT');
  await fs.writeFile(primaryPath,JSON.stringify(primary),{mode:0o600});
  console.log('WHATJOBS_MASTER_READY',primary.records.length,primary.scopes.length);
 }else{
  assert.ok(packagePath&&outputPath);
  const primary=JSON.parse(await fs.readFile(primaryPath,'utf8'));
  const pkg=JSON.parse(await fs.readFile(packagePath,'utf8'));
  assert.equal(pkg.date,londonDay());assert.equal(primary.feedDate,pkg.date);
  if(production)assert.equal(pkg.limit,process.env.ONTAP_WHATJOBS_MAX_LIVE==='FULL'?'FULL':Number(process.env.ONTAP_WHATJOBS_MAX_LIVE));
  const allowed=new Set(primary.scopes.map(s=>s.scope));
  const saved=await writeWhatJobs(c,pkg,allowed,{production,expectedPrimaryHash:contentHash(primary),recoveryRunId});
  const ready={date:pkg.date,limit:pkg.limit,runId:saved.runId,recoveryRunId,records:saved.records.map(({publicId,scopes,display})=>({publicId,scopes,display})),primaryScopes:primary.scopes};
  await fs.writeFile(outputPath,JSON.stringify(ready),{mode:0o600});
  console.log('WHATJOBS_STAGE_READY',saved.records.length,'duplicate decisions',saved.duplicateDecisions.length);
 }
}finally{await c.end();}
