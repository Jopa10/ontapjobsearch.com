import test from 'node:test';
import assert from 'node:assert/strict';
import {publishedIds,reconcile} from './reconcile-publication-status.mjs';
const source={schemaVersion:1,scopeCount:200,rowCount:4,scopes:Object.fromEntries(Array.from({length:200},(_,i)=>[String(i),i===0?[{source:'JobG8',job_id:'a'},{source:'JobG8',job_id:'b'},{source:'NHS Jobs',job_id:'c'}]:i===1?[{source:'JobG8',job_id:'a'}]:[]]))};
test('deduplicates JobG8 IDs and ignores non-JobG8',()=>assert.deepEqual(publishedIds(source),['a','b']));
test('rejects incomplete inventory',()=>assert.throws(()=>publishedIds({...source,rowCount:5})));
function mock(matched,readback){const calls=[];return {calls,query:async(sql)=>{calls.push(sql);if(sql.startsWith('SELECT DISTINCT'))return {rows:(sql.includes("publication_status='published'")?readback:matched).map(public_id=>({public_id}))};return {rowCount:2};}};}
test('commits only after exact readback',async()=>{const c=mock(['a','b'],['a','b']);assert.deepEqual(await reconcile(c,['a','b']),{status:'passed',published:2,changed:2});assert.equal(c.calls.at(-1),'COMMIT');});
test('missing master rolls back without status update',async()=>{const c=mock(['a'],[]);await assert.rejects(reconcile(c,['a','b']));assert.equal(c.calls.at(-1),'ROLLBACK');assert.ok(!c.calls.some(x=>x.startsWith('UPDATE')));});
test('readback mismatch rolls back',async()=>{const c=mock(['a','b'],['a']);await assert.rejects(reconcile(c,['a','b']));assert.equal(c.calls.at(-1),'ROLLBACK');});
