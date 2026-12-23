import assert from 'node:assert/strict';
import test from 'node:test';
import {reconcilePublisherScopes} from './publisher-guard-removals.mjs';
const primary = [{scope:'finance:London',jobg8_ids:['a','b','c']},{scope:'admin:London',jobg8_ids:['d']}];
const actual = [{scope:'finance:London',jobg8Ids:['a','c']},{scope:'admin:London',jobg8Ids:['d']}];
test('only verified guard removals accepted',()=>{
  const proof={'finance:London':['b']};
  assert.deepEqual(reconcilePublisherScopes(primary,actual,proof),{removed:proof,finalIds:['a','c','d']});
  assert.throws(()=>reconcilePublisherScopes(primary,actual,{}));
  assert.throws(()=>reconcilePublisherScopes(primary,[{...actual[0],jobg8Ids:['a','x','c']},actual[1]],proof));
  assert.throws(()=>reconcilePublisherScopes(primary,[{...actual[0],jobg8Ids:['c','a']},actual[1]],proof));
  assert.throws(()=>reconcilePublisherScopes(primary,[actual[0],actual[0]],proof));
});
