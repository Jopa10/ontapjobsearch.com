import assert from 'node:assert/strict'
import fs from 'node:fs'
import { test } from 'node:test'
import { buildSitemap } from '../lib/sitemap-inventory'
import { renderSitemap } from '../lib/sitemap-xml'
import { getPublishedJobs } from '../lib/published-jobs'
import { getJobPath } from '../lib/job-path'

test('static sitemap preserves all current inventory URLs and last-modified dates', () => {
  const entries = buildSitemap()
  const xml = fs.readFileSync('public/sitemap.xml', 'utf8')
  assert.equal(xml, renderSitemap(entries))
  const jobEntries = entries.filter(entry => entry.url.startsWith('https://www.ontapjobsearch.com/jobs/'))
  const jobs = getPublishedJobs()
  assert.equal(jobEntries.length, jobs.length)
  assert.deepEqual(jobEntries.map(entry => entry.url),
    jobs.map(job => 'https://www.ontapjobsearch.com' + getJobPath(job.job_id)))
  assert.equal((xml.match(/<url>/g) || []).length, entries.length)
  assert.ok(entries.some(entry => entry.url === 'https://www.ontapjobsearch.com/'))
  assert.ok(!fs.existsSync('app/sitemap.ts'), 'sitemap must not deploy a serverless function')
})

test('XML escapes URLs and serializes dates without inventing missing dates', () => {
  const xml = renderSitemap([
    { url: 'https://example.com/?a=1&b=<x>', lastModified: new Date('2027-01-01T00:00:00Z') },
    { url: 'https://example.com/undated' },
  ])
  assert.ok(xml.includes('<loc>https://example.com/?a=1&amp;b=&lt;x&gt;</loc>'))
  assert.ok(xml.includes('<lastmod>2027-01-01T00:00:00.000Z</lastmod>'))
  assert.equal((xml.match(/<lastmod>/g) || []).length, 1)
})
