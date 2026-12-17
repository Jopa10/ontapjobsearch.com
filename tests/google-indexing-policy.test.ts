import assert from 'node:assert/strict';
import test from 'node:test';
import {
  createDeletionCandidate,
  pacificDate,
  selectIndexingCandidates,
  isCoreIndexingFamily,
  primaryIndexingFamily,
  indexingPublishedFamilies,
  indexingTitlePriority,
  quotaEligible,
  eligibleNewListingAge,
  quotaPartTime,
  quotaTitleFit,
  type IndexingCandidate,
  type IndexingLane,
} from '../lib/google-indexing-policy';

function candidates(lane: IndexingLane, count: number): IndexingCandidate[] {
  return Array.from({ length: count }, (_, index) => ({
    url: `https://www.ontapjobsearch.com/jobs/${lane}-${String(index).padStart(3, '0')}`,
    type: lane === 'deletion' ? 'URL_DELETED' : 'URL_UPDATED',
    source: lane === 'new_non_jobg8' ? 'nhs' : 'jobg8',
    lane,
    fingerprint: lane === 'deletion' ? undefined : `hash-${index}`,
    postedDate: `2026-09-${String(30 - (index % 20)).padStart(2, '0')}`,
    qualityScore: 12 - (index % 3),
    deletionRisk: lane === 'deletion' ? 3 : 0,
  }));
}

const config = {
  dailyQuota: 200,
  newNonJobg8Reserve: 20,
  deletionReserve: 20,
  partTimeJobG8DailyLimit: 25,
};

test('keeps deletion notifications queued until Google accepts them', () => {
  const url = 'https://www.ontapjobsearch.com/jobs/jobg8-queued-deletion';
  const submitted = { source: 'jobg8' as const, hasValidThrough: false };
  const observation = {
    fingerprint: 'old-fingerprint',
    source: 'jobg8' as const,
    firstObservedDate: '2026-10-01',
  };

  const firstDay = createDeletionCandidate(url, submitted, observation, '2026-10-09');
  assert.equal(firstDay.observed.missingSinceDate, '2026-10-09');
  assert.equal(firstDay.candidate.type, 'URL_DELETED');

  const nextDay = createDeletionCandidate(
    url,
    submitted,
    firstDay.observed,
    '2026-10-10'
  );
  assert.equal(nextDay.observed.missingSinceDate, '2026-10-09');
  assert.equal(nextDay.candidate.type, 'URL_DELETED');
  assert.deepEqual(selectIndexingCandidates([nextDay.candidate], [], config), [
    nextDay.candidate,
  ]);
});

test('uses JobG8 capacity first and caps non-JobG8 jobs at 20', () => {
  const selected = selectIndexingCandidates(
    [
      ...candidates('new_jobg8', 250),
      ...candidates('new_non_jobg8', 40),
      ...candidates('deletion', 40),
      ...candidates('material_update', 20),
    ],
    [],
    config
  );
  assert.equal(selected.length, 200);
  assert.equal(selected.filter((item) => item.source === 'jobg8' && item.type === 'URL_UPDATED').length, 180);
  assert.equal(selected.filter((item) => item.source !== 'jobg8' && item.type === 'URL_UPDATED').length, 0);
  assert.equal(selected.filter((item) => item.type === 'URL_DELETED').length, 20);
});

test('does not release unused JobG8 capacity to non-JobG8 jobs', () => {
  const pool = [
    ...candidates('new_jobg8', 250),
    ...candidates('new_non_jobg8', 5),
    ...candidates('deletion', 5),
  ];
  const selected = selectIndexingCandidates(pool, [], config);
  assert.equal(selected.length, 200);
  assert.equal(selected.filter((item) => item.source === 'jobg8' && item.type === 'URL_UPDATED').length, 195);
  assert.equal(selected.filter((item) => item.source !== 'jobg8' && item.type === 'URL_UPDATED').length, 0);
});

test('shares the daily allowance and never retries the same URL/type', () => {
  const pool = candidates('new_jobg8', 250);
  const previous = pool.slice(0, 150).map((item) => ({
    url: item.url,
    type: item.type,
    lane: item.lane,
  }));
  const selected = selectIndexingCandidates(pool, previous, config);
  assert.equal(selected.length, 50);
  assert.equal(
    selected.some((item) => previous.some((attempt) => attempt.url === item.url)),
    false
  );
});

test('uses the real America/Los_Angeles day across daylight-saving boundaries', () => {
  assert.equal(pacificDate(new Date('2026-03-08T07:59:59Z')), '2026-03-07');
  assert.equal(pacificDate(new Date('2026-03-08T08:00:00Z')), '2026-03-08');
  assert.equal(pacificDate(new Date('2026-11-01T06:59:59Z')), '2026-10-31');
  assert.equal(pacificDate(new Date('2026-11-01T07:00:00Z')), '2026-11-01');
});

test('uses a future quota increase without changing the protected allocations', () => {
  const selected = selectIndexingCandidates(
    [
      ...candidates('new_jobg8', 2_000),
      ...candidates('new_non_jobg8', 30),
      ...candidates('deletion', 30),
    ],
    [],
    { ...config, dailyQuota: 1_500 }
  );
  assert.equal(selected.length, 1_500);
  assert.equal(selected.filter((item) => item.source === 'jobg8' && item.type === 'URL_UPDATED').length, 1_480);
  assert.equal(selected.filter((item) => item.source !== 'jobg8' && item.type === 'URL_UPDATED').length, 0);
  assert.equal(selected.filter((item) => item.lane === 'deletion').length, 20);
});

test('retains future protected slots after an earlier high-quota push run', () => {
  const earlier = candidates('new_jobg8', 500).map((item) => ({
    url: item.url,
    type: item.type,
    lane: item.lane,
  }));
  const selected = selectIndexingCandidates(candidates('new_jobg8', 2_000), earlier, {
    ...config,
    dailyQuota: 1_500,
  });
  assert.equal(selected.length, 1_000);
  assert.equal(earlier.length + selected.length, 1_500);
});


test('prioritises up to 25 part-time JobG8 URLs without exceeding the daily quota', () => {
  const partTime = Array.from({ length: 35 }, (_, index) => ({
    ...candidates('new_jobg8', 1)[0],
    url: `https://www.ontapjobsearch.com/jobs/part-time-${String(index).padStart(2, '0')}`,
    partTimeJobG8Priority: true,
    popularPartTimeMarket: index < 10,
    postedDate: `2026-11-${String(25 - (index % 20)).padStart(2, '0')}`,
    partTimeQueueDate: '2026-11-25',
  }));
  const selected = selectIndexingCandidates(
    [...partTime, ...candidates('new_jobg8', 175), ...candidates('new_non_jobg8', 20)],
    [],
    config
  );

  assert.equal(selected.length, 200);
  assert.equal(selected.filter((item) => item.partTimeJobG8Priority).length, 25);
  assert.equal(selected.filter((item) => item.source !== 'jobg8' && item.type === 'URL_UPDATED').length, 0);
});

test('processes fresh and newer part-time batches first, then popular markets and newest jobs', () => {
  const partTime = [
    { ...candidates('new_jobg8', 1)[0], url: 'https://example.com/fresh', partTimeJobG8Priority: true, popularPartTimeMarket: false },
    { ...candidates('new_jobg8', 1)[0], url: 'https://example.com/older-batch-popular-newest', partTimeJobG8Priority: true, popularPartTimeMarket: true, partTimeQueueDate: '2026-11-20', postedDate: '2026-11-19' },
    { ...candidates('new_jobg8', 1)[0], url: 'https://example.com/older-batch-popular-older', partTimeJobG8Priority: true, popularPartTimeMarket: true, partTimeQueueDate: '2026-11-20', postedDate: '2026-11-18' },
    { ...candidates('new_jobg8', 1)[0], url: 'https://example.com/older-batch-other-market', partTimeJobG8Priority: true, popularPartTimeMarket: false, partTimeQueueDate: '2026-11-20', postedDate: '2026-11-25' },
    { ...candidates('new_jobg8', 1)[0], url: 'https://example.com/new-batch-popular', partTimeJobG8Priority: true, popularPartTimeMarket: true, partTimeQueueDate: '2026-11-25', postedDate: '2026-11-25' },
  ];
  const selected = selectIndexingCandidates(partTime, [], {
    ...config,
    dailyQuota: 4,
    deletionReserve: 0,
    partTimeJobG8DailyLimit: 4,
  });

  assert.deepEqual(selected.map((item) => item.url), [
    'https://example.com/fresh',
    'https://example.com/new-batch-popular',
    'https://example.com/older-batch-popular-newest',
    'https://example.com/older-batch-popular-older',
  ]);
});

test('counts earlier part-time submissions against priority but allows unused quota overflow', () => {
  const previouslySubmitted = Array.from({ length: 25 }, (_, index) => ({
    url: `https://www.ontapjobsearch.com/jobs/already-sent-${index}`,
    type: 'URL_UPDATED' as const,
    lane: 'new_jobg8' as const,
    source: 'jobg8' as const,
    partTimeJobG8Priority: true,
  }));
  const selected = selectIndexingCandidates(
    [
      ...Array.from({ length: 10 }, (_, index) => ({
        ...candidates('new_jobg8', 1)[0],
        url: `https://www.ontapjobsearch.com/jobs/part-time-new-${index}`,
        partTimeJobG8Priority: true,
      })),
      ...candidates('new_jobg8', 3),
    ],
    previouslySubmitted,
    { ...config, dailyQuota: 30 }
  );

  assert.equal(selected.filter((item) => item.partTimeJobG8Priority).length, 2);
  assert.equal(selected.length, 5);
  assert.equal(selected.filter((item) => !item.partTimeJobG8Priority).length, 3);
});

test('uses overflow part-time JobG8 only after ordinary allocations, preserving queue order and caps', () => {
  const partTime = candidates('recent_skipped', 47).map((item, index) => ({
    ...item,
    partTimeJobG8Priority: true,
    popularPartTimeMarket: index % 2 === 0,
    partTimeQueueDate: index < 30 ? '2026-11-25' : '2026-11-26',
  }));
  const selected = selectIndexingCandidates([
    ...partTime,
    ...candidates('new_jobg8', 106),
    ...candidates('new_non_jobg8', 40),
    ...candidates('deletion', 40),
  ], [], config);
  assert.equal(selected.length, 193);
  assert.equal(selected.filter((item) => item.partTimeJobG8Priority).length, 47);
  assert.equal(selected.filter((item) => item.type === 'URL_DELETED').length, 20);
  assert.equal(selected.filter((item) => item.source === 'nhs').length, 20);
  assert.equal(selected.filter((item) => item.lane === 'new_jobg8').length, 106);
  assert.equal(new Set(selected.map((item) => item.url)).size, selected.length);
  const priorityAndOverflow = selected.filter((item) => item.partTimeJobG8Priority);
  assert.deepEqual(priorityAndOverflow.map((item) => item.url),
    selectIndexingCandidates(partTime, [], config).map((item) => item.url));
  assert.equal(selected.slice(0, 45).filter((item) => item.partTimeJobG8Priority).length, 25);
  assert.equal(selected.slice(171).filter((item) => item.partTimeJobG8Priority).length, 22);
});

test('only the approved four families are eligible for indexing updates', () => {
  for (const family of ['Admin/Service – Office Support', 'Finance / Accounts', 'Legal Assistant / Paralegal', 'Marketing']) {
    assert.equal(isCoreIndexingFamily(family), true);
  }
  for (const family of ['Support Worker – Wide', 'Customer Sales / Sales Advisor', 'Customer Service / Contact Centre', 'HR / Recruitment', 'Warehouse / Logistics', 'Unspecified', '']) {
    assert.equal(isCoreIndexingFamily(family), false);
  }
  assert.equal(isCoreIndexingFamily(' ADMIN/SERVICE - Office Support '), true);
});

test('primary occupational family is independent of page reading order', () => {
  const admin = 'Admin/Service – Office Support';
  const finance = 'Finance / Accounts';
  for (const title of ['Credit Controller','Accounts Assistant','Payroll Administrator','Bookkeeper']) {
    assert.equal(primaryIndexingFamily({title,category:admin,published_families:[admin,finance]}),finance);
    assert.equal(primaryIndexingFamily({title,category:finance,published_families:[finance,admin]}),finance);
  }
  assert.equal(primaryIndexingFamily({title:'Legal Secretary',category:admin,published_families:[admin,'Legal Assistant / Paralegal']}),'Legal Assistant / Paralegal');
  assert.equal(primaryIndexingFamily({title:'Marketing Assistant',category:admin,published_families:[admin,'Marketing']}),'Marketing');
  assert.equal(primaryIndexingFamily({title:'Office Administrator',category:admin}),admin);
  assert.equal(primaryIndexingFamily({title:'Payroll Administrator',category:admin}),finance);
  assert.equal(primaryIndexingFamily({title:'Payroll Administrator',category:'Support Worker – Wide'}),null);
  assert.deepEqual(indexingPublishedFamilies({category:admin,published_families:[finance,admin,finance]}),[admin,finance]);
});

test('provisional title groups preserve ordinary finance priority and recognise part-time administrators', () => {
  for (const title of ['Office Administrator','Executive Assistant','School Receptionist','Digital Marketing Assistant']) assert.equal(indexingTitlePriority(title,false),2);
  assert.equal(indexingTitlePriority('Temporary Part-time Administrator',true),2);
  assert.equal(indexingTitlePriority('Administrator (20 hours)',true),2);
  assert.equal(indexingTitlePriority('Administrator',false),2);
  for (const title of ['Temporary Administrator','Marketing Assistant','Temporary Marketing Assistant - Newcastle City Centre']) assert.equal(indexingTitlePriority(title,false),2);
  for (const title of ['Finance Administrator','Sales Administrator','Marketing Coordinator','Administrator Supervisor']) assert.equal(indexingTitlePriority(title,false),0);
  assert.equal(indexingTitlePriority('Conveyancing Assistant',false),1);
  for (const title of ['Credit Controller','Accounts Assistant','Bookkeeper','Payroll Administrator','Part-time Payroll Administrator']) assert.equal(indexingTitlePriority(title,true),0);
});

test('same-date titles outrank geography, but newer ordinary jobs outrank older priority jobs', () => {
  const base = candidates('new_jobg8',1)[0];
  const make = (url:string,titlePriority:0|1|2,popularPartTimeMarket:boolean,postedDate='2026-12-03') => ({...base,url,titlePriority,popularPartTimeMarket,postedDate});
  const items = [make('b-popular',0,true),make('a-other',2,false),make('a-popular',2,true),make('b-plus',1,true),make('older-a',2,true,'2026-12-02')];
  assert.deepEqual(selectIndexingCandidates(items,[],config).map(x=>x.url),['a-popular','a-other','b-plus','b-popular','older-a']);
  const pt = items.slice(0,4).map(x=>({...x,partTimeJobG8Priority:true}));
  assert.deepEqual(selectIndexingCandidates(pt,[],config).map(x=>x.url),['a-popular','a-other','b-plus','b-popular']);
});

test('API eligibility rejects Saturday outliers without changing family membership', () => {
 const category='Marketing';
 for(const title of ['Marketing Manager','Trainee Digital Marketing Manager','Brand & Marketing Manager','Head of E-Commerce','Senior Digital Marketing Executive','Temporary Digital Marketing Project Manager','Graduate Marketing Assistant','Graduate Accounts Assistant','Polish Speaking Accounts Payable Assistant','Customer Service Advisor','Service Desk Junior Analyst','Recovery Worker','Principal Engineer']) assert.equal(quotaEligible({title,category}),false,title);
 for(const title of ['Digital Marketing Assistant','Marketing Executive','Accounts Assistant','Conveyancing Assistant','Office Administrator']) assert.equal(quotaEligible({title,category}),true,title);
 assert.equal(primaryIndexingFamily({title:'Marketing Manager',category}),category);
});
test('API salary and conflicting hours checks',()=>{
 const base={title:'Office Administrator',category:'Admin/Service – Office Support'};
 assert.equal(quotaEligible({...base,title:'Patent Secretary circa £50,000'}),false);
 assert.equal(quotaEligible({...base,description:'Salary: £50,000 per annum.'}),false);
 assert.equal(quotaEligible({...base,salary_min:'700',salary_period:'Daily'}),false);
 assert.equal(quotaEligible({...base,salary_min:'35000',salary_max:'45000',salary_period:'Annual'}),true);
 assert.equal(quotaEligible({...base,description:'Responsible for a budget of £100,000.'}),true);
 assert.equal(quotaPartTime({title:'Part-Time Credit Control Administrator',work_pattern:'Full Time'}),true);
 assert.equal(quotaPartTime({title:'Administrator',work_pattern:'Full Time'}),false);
});
test('precise titles outrank ambiguous titles on equal date and priority',()=>{
 const base=candidates('new_jobg8',1)[0];
 const items=[{...base,url:'ambiguous',titleFit:quotaTitleFit('Client Coordinator'),popularPartTimeMarket:true},{...base,url:'precise',titleFit:quotaTitleFit('Accounts Assistant'),popularPartTimeMarket:false}];
 assert.deepEqual(selectIndexingCandidates(items,[],config).map(x=>x.url),['precise','ambiguous']);
});

test('five-day ordinary queue prioritises title, then freshness, and keeps stale jobs behind recent jobs', () => {
  const base = candidates('new_jobg8',1)[0];
  const make = (url:string,titlePriority:0|1|2,postedDate:string) => ({...base,url,titlePriority,postedDate});
  const items = [
    make('today-b',0,'2026-12-07'),make('boundary-a',2,'2026-12-02'),
    make('today-a',2,'2026-12-07'),make('yesterday-b-plus',1,'2026-12-06'),
    make('stale-a',2,'2026-12-01'),make('staler-b',0,'2026-11-30'),
    make('unknown-a',2,''),
  ];
  assert.deepEqual(selectIndexingCandidates(items,[],{...config,selectionDate:'2026-12-07'}).map(x=>x.url),
    ['today-a','boundary-a','yesterday-b-plus','today-b','stale-a','staler-b','unknown-a']);
});

test('five-day window preserves protected part-time and deletion allocations', () => {
  const base=candidates('new_jobg8',1)[0];
  const pt={...base,url:'protected-pt',postedDate:'2026-12-07',titlePriority:0 as const,partTimeJobG8Priority:true};
  const a={...base,url:'ordinary-a',postedDate:'2026-12-02',titlePriority:2 as const};
  const deletion=candidates('deletion',1)[0];
  assert.deepEqual(selectIndexingCandidates([a,pt,deletion],[],{...config,selectionDate:'2026-12-07',dailyQuota:2}).map(x=>x.url),[deletion.url,pt.url]);
});


test('owner-approved finance A priorities and narrow graduate exception', () => {
  const category = 'Finance / Accounts';
  for (const title of ['Junior Finance Assistant', 'Accounts Administrator', 'Graduate Finance Assistant', 'Part-time Graduate Finance Assistant']) {
    assert.equal(indexingTitlePriority(title, false), 2, title);
    assert.equal(quotaEligible({ title, category }), true, title);
  }
  assert.equal(indexingTitlePriority('Credit Controller', false), 0);
  assert.equal(quotaEligible({ title: 'Credit Controller', category }), true);
  for (const title of ['Graduate Accountant', 'Graduate Accounts Assistant', 'Senior Graduate Finance Assistant', 'Polish Speaking Graduate Finance Assistant']) {
    assert.equal(quotaEligible({ title, category }), false, title);
  }
  assert.equal(quotaEligible({ title: 'Graduate Finance Assistant', category, salary_min: '45000', salary_period: 'Annual' }), false);
  assert.equal(quotaEligible({ title: 'Graduate Finance Assistant', category: 'Support Worker' }), false);
});

test('WhatJobs uses at most ten of the shared non-JobG8 slots across attempts',()=>{
  const w=candidates('new_non_jobg8',30).map((j,i)=>({...j,source:'other' as const,url:'https://www.ontapjobsearch.com/jobs/whatjobs-'+i.toString(16).padStart(64,'0')}));
  const other=candidates('new_non_jobg8',30);
  const previous=w.slice(0,4).map(j=>({url:j.url,type:j.type,lane:j.lane,source:j.source}));
  const selected=selectIndexingCandidates([...w,...other],previous,config);
  assert.equal(selected.filter(j=>j.url.includes('/whatjobs-')).length,6);
  assert.equal(selected.length,16);
  const protectedSelection=selectIndexingCandidates([...w,...other,...candidates('new_jobg8',250),...candidates('deletion',20)],[],config);
  assert.equal(protectedSelection.filter(j=>j.source==='jobg8'&&j.type==='URL_UPDATED').length,180);
  assert.equal(protectedSelection.filter(j=>j.url.includes('/whatjobs-')).length,0);
});

test('new listing quota only for 0–5 days, without inventing legacy source dates',()=>{
  assert.equal(eligibleNewListingAge('2026-12-12','2026-12-17'),true);
  assert.equal(eligibleNewListingAge('2026-12-11','2026-12-17'),false);
  assert.equal(eligibleNewListingAge('2026-12-18','2026-12-17'),false);
  assert.equal(eligibleNewListingAge('','2026-12-17'),true);
});
