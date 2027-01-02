import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import test from 'node:test';
import {validate} from './whatjobs-trial-writer.mjs';

const scope='admin_service:London';
const date='2027-01-02';
const records=Array.from({length:2000},(_,i)=>{
 const providerId='fixture-'+i;
 const publicId='whatjobs-'+createHash('sha256').update(providerId).digest('hex');
 return {providerId,publicId,position:i+1,scopes:[scope],display:{job_id:publicId,source:'WhatJobs',title:'Office Administrator',company:'Fixture employer',location:'London',description:'Fixture vacancy',apply_url:'https://example.test/'+i,posted_date:date}};
});
const pkg={date,rulesRevision:'fixture',sourceHealthy:true,receivedCount:2000,limit:'FULL',records};
test('full cohort has no arbitrary ceiling but still requires all source safeguards',()=>{
 assert.doesNotThrow(()=>validate(pkg,new Set([scope])));
 assert.throws(()=>validate({...pkg,limit:750},new Set([scope])));
 assert.throws(()=>validate({...pkg,receivedCount:1999},new Set([scope])));
 assert.throws(()=>validate({...pkg,sourceHealthy:false},new Set([scope])));
 const invalid={...records[0],display:{...records[0].display,company:'WhatJobs Direct'}};
 assert.throws(()=>validate({...pkg,records:[invalid,...records.slice(1)]},new Set([scope])),/Commercially excluded/);
});
