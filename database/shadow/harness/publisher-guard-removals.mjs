import assert from 'node:assert/strict';

// Exact scope comparison, with only independently verified guard deletions.
export function reconcilePublisherScopes(primary, actual, removals) {
  const expected = new Map(primary.map(s => [s.scope, s.jobg8_ids]));
  assert.equal(expected.size, primary.length);
  assert.equal(actual.length, expected.size, 'Published scope count differs from Neon');
  const seen = new Set(), finalIds = new Set(), removed = {};
  for (const scope of actual) {
    assert.ok(expected.has(scope.scope) && !seen.has(scope.scope), 'Unexpected or duplicate published scope: ' + scope.scope);
    seen.add(scope.scope);
    const ids = expected.get(scope.scope);
    const approved = new Set(removals[scope.scope] ?? []);
    const final = ids.filter(id => !approved.has(id));
    assert.deepEqual(scope.jobg8Ids, final, 'Unexplained JobG8 inventory change: ' + scope.scope);
    const missing = ids.filter(id => approved.has(id));
    if (missing.length) removed[scope.scope] = missing;
    final.forEach(id => finalIds.add(id));
  }
  return {removed, finalIds: [...finalIds].sort()};
}
