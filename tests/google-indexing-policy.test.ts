import assert from 'node:assert/strict';
import test from 'node:test';
import {
  createDeletionCandidate,
  applyDeletionVisibility,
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
  commercialBucket,
  preferredSalaryBand,
  type CommercialBucket,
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
    ...(lane === 'deletion' ? {missingSinceDate:'2026-12-10', deletionVisibility:{clicks:0, impressions:1, lastVisibleDate:'2026-12-19'}} : {}),
  }));
}

const config = {
  dailyQuota: 200,
  newNonJobg8Reserve: 20,
  deletionReserve: 20,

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
  assert.deepEqual(selectIndexingCandidates([nextDay.candidate], [], config), []);
  assert.equal(applyDeletionVisibility([nextDay.candidate], [{url,reportDate:'2026-10-10',clicks:0,impressions:1}], '2026-10-13'),1);
  assert.deepEqual(selectIndexingCandidates([nextDay.candidate], [], config), [nextDay.candidate]);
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

test('API eligibility rejects Saturday outliers without changing family membership', () => {
 const category='Marketing';
 for(const title of ['Marketing Manager','Trainee Digital Marketing Manager','Brand & Marketing Manager','Head of E-Commerce','Senior Digital Marketing Executive','Temporary Digital Marketing Project Manager','Polish Speaking Accounts Payable Assistant','Customer Service Advisor','Service Desk Junior Analyst','Recovery Worker','Principal Engineer']) assert.equal(quotaEligible({title,category}),false,title);
 for(const title of ['Graduate Marketing Assistant','Graduate Accounts Assistant','Digital Marketing Assistant','Marketing Executive','Accounts Assistant','Conveyancing Assistant','Office Administrator']) assert.equal(quotaEligible({title,category}),true,title);
 assert.equal(primaryIndexingFamily({title:'Marketing Manager',category}),category);
});
test('API salary and conflicting hours checks',()=>{
 const base={title:'Office Administrator',category:'Admin/Service – Office Support'};
 assert.equal(quotaEligible({...base,title:'Patent Secretary circa £50,001'}),false);
 assert.equal(quotaEligible({...base,description:'Salary: £50,001 per annum.'}),false);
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

test('five-day ordinary queue prioritises title within the recent window, and keeps stale jobs behind recent jobs', () => {
  const base = candidates('new_jobg8',1)[0];
  const make = (url:string,titlePriority:0|1|2,postedDate:string) => ({...base,url,titlePriority,postedDate});
  const items = [
    make('today-b',0,'2026-12-07'),make('boundary-a',2,'2026-12-02'),
    make('today-a',2,'2026-12-07'),make('yesterday-b-plus',1,'2026-12-06'),
    make('stale-a',2,'2026-12-01'),make('staler-b',0,'2026-11-30'),
    make('unknown-a',2,''),
  ];
  assert.deepEqual(selectIndexingCandidates(items,[],{...config,selectionDate:'2026-12-07'}).map(x=>x.url),
    ['today-a','boundary-a','yesterday-b-plus','today-b','stale-a','unknown-a','staler-b']);
});

test('new listing quota only for 0–5 days, without inventing legacy source dates',()=>{
  assert.equal(eligibleNewListingAge('2026-12-12','2026-12-17'),true);
  assert.equal(eligibleNewListingAge('2026-12-11','2026-12-17'),false);
  assert.equal(eligibleNewListingAge('2026-12-18','2026-12-17'),false);
  assert.equal(eligibleNewListingAge('','2026-12-17'),true);
});

test('commercial targets, trial slots and deletion allowance reconcile to 200', () => {
  const buckets: CommercialBucket[] = ['early_career','finance','admin','legal','marketing'];
  const pool = buckets.flatMap(bucket => candidates('new_jobg8',100).map(c => ({...c,url:c.url+'-'+bucket,commercialBucket:bucket})));
  const whatjobs = candidates('new_non_jobg8', 20).map((c,i)=>({...c,source:'other' as const,url:'https://www.ontapjobsearch.com/jobs/whatjobs-'+i.toString(16).padStart(64,'0')}));
  const selected = selectIndexingCandidates([...pool,...whatjobs,...candidates('deletion',30),...candidates('new_non_jobg8',30)],[],config);
  assert.equal(selected.length,200);
  assert.deepEqual(buckets.map(bucket=>selected.filter(c=>c.commercialBucket===bucket).length),[50,45,40,25,15]);
  assert.equal(selected.filter(c=>c.url.includes('/whatjobs-')).length,5);
  assert.equal(selected.filter(c=>c.type==='URL_DELETED').length,20);
  const earlier=selected.slice(0,100);
  const retry=selectIndexingCandidates([...pool,...whatjobs,...candidates('deletion',30)],earlier,config);
  assert.equal(retry.length,100);
  assert.deepEqual(buckets.map(bucket=>[...earlier,...retry].filter(c=>c.commercialBucket===bucket).length),[50,45,40,25,15]);
});

test('unused occupational and WhatJobs slots release to JobG8, NHS remains capped fallback',()=>{
  const pool = candidates('new_jobg8',250).map(c=>({...c,commercialBucket:'admin' as const}));
  assert.equal(selectIndexingCandidates(pool,[],config).length,200);
  const selected=selectIndexingCandidates([...pool.slice(0,10),...candidates('new_non_jobg8',30)],[],config);
  assert.equal(selected.filter(c=>c.source==='nhs').length,20);
});

test('direct employer evidence beats recruiter without excluding agency or part-time jobs',()=>{
  const c=candidates('new_jobg8',1)[0];
  const list=[{...c,url:'agency',employerPriority:0,titlePriority:2 as const},
    {...c,url:'direct-pt',employerPriority:3,partTime:true},
    {...c,url:'direct-ft',employerPriority:3,partTime:false},
    {...c,url:'listed-proxy',employerPriority:1}];
  assert.deepEqual(selectIndexingCandidates(list,[],config).map(x=>x.url),['direct-ft','direct-pt','listed-proxy','agency']);
});

test('genuine graduate and trainee roles across core families compete in one bucket',()=>{
  const cat='Finance / Accounts';
  for(const title of ['Graduate Accountant','Graduate Accounts Assistant','Junior Finance Assistant','Trainee Accountant','Assistant Accountant']){
    assert.equal(quotaEligible({title,category:cat}),true);
    assert.equal(commercialBucket({title,category:cat}),'early_career');
  }
  assert.equal(commercialBucket({title:'Graduate Marketing Assistant',category:'Marketing'}),'early_career');
  assert.equal(commercialBucket({title:'Credit Controller',category:cat}),'finance');
  assert.equal(quotaEligible({title:'Senior Graduate Finance Assistant',category:cat}),false);
  assert.equal(quotaEligible({title:'Graduate Finance Assistant',category:cat,salary_min:'50001',salary_period:'Annual'}),false);
  assert.equal(quotaEligible({title:'Graduate Finance Assistant',category:cat,salary_min:'45000',salary_period:'Annual'}),true);
  assert.equal(preferredSalaryBand({salary_min:'30000',salary_period:'Annual'}),true);
  assert.equal(preferredSalaryBand({salary_min:'30000',salary_period:''}),false);
});

test('only recently visible URLs after disappearance consume deletion slots',()=>{
  const [a,b,c,d,e,f]=candidates('deletion',6);
  const rows=[
    {url:a.url,reportDate:'2026-12-18',clicks:0,impressions:3},
    {url:b.url,reportDate:'2026-12-17',clicks:1,impressions:2},
    {url:b.url,reportDate:'2026-12-19',clicks:1,impressions:4},
    {url:c.url,reportDate:'2026-12-10',clicks:3,impressions:5}, // same day: ambiguous
    {url:d.url,reportDate:'2026-12-09',clicks:3,impressions:5}, // before removal
    {url:e.url,reportDate:'2026-12-21',clicks:3,impressions:5}, // not settled
    {url:f.url,reportDate:'2026-12-19',clicks:0,impressions:0},
  ];
  const pending=[a,b,c,d,e,f];
  assert.equal(applyDeletionVisibility(pending,rows,'2026-12-22'),2);
  assert.deepEqual(b.deletionVisibility,{clicks:2,impressions:6,lastVisibleDate:'2026-12-19'});
  const pool=[...pending,...candidates('new_jobg8',250)];
  const selected=selectIndexingCandidates(pool,[],config);
  assert.deepEqual(selected.filter(x=>x.type==='URL_DELETED').map(x=>x.url),[b.url,a.url]);
  assert.equal(selected.filter(x=>x.type==='URL_UPDATED').length,198);
  assert.equal(selected.length,200);
});

test('missing visibility evidence releases all deletion capacity; old queue is not discarded',()=>{
  const pending=candidates('deletion',30);
  assert.equal(applyDeletionVisibility(pending,[],'2026-12-22'),0);
  const selected=selectIndexingCandidates([...pending,...candidates('new_jobg8',250)],[],config);
  assert.equal(selected.filter(x=>x.type==='URL_DELETED').length,0);
  assert.equal(selected.length,200);
  assert.equal(pending.length,30);
});

test('deletion evidence beyond the fourteen-day window is ignored, with daily cap and prior attempts honoured',()=>{
  const pending=candidates('deletion',30).map(c=>({...c,missingSinceDate:'2026-11-01'}));
  const rows=pending.map((c,i)=>({url:c.url,reportDate:i===0?'2026-12-07':'2026-12-19',clicks:0,impressions:i+1}));
  assert.equal(applyDeletionVisibility(pending,rows,'2026-12-22'),29);
  const prior=selectIndexingCandidates(pending,[],{...config,deletionReserve:5});
  const selected=selectIndexingCandidates([...pending,...candidates('new_jobg8',250)],prior,config);
  assert.equal(selected.filter(x=>x.type==='URL_DELETED').length,15);
  assert.equal(prior.length+selected.length,200);
  assert.ok(selected.every(c=>c.url!==pending[0].url));
});
