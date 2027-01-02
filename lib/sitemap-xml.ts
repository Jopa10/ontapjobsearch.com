import type { SitemapEntry } from './sitemap-inventory'

function escapeXml(value: string): string {
  return value.replace(/[&<>"']/g, (character) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&apos;',
  })[character]!)
}

export function renderSitemap(entries: readonly SitemapEntry[]): string {
  return [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ...entries.map(({ url, lastModified }) =>
      '  <url>\n    <loc>' + escapeXml(url) + '</loc>' +
      (lastModified ? '\n    <lastmod>' + lastModified.toISOString() + '</lastmod>' : '') +
      '\n  </url>'),
    '</urlset>',
    '',
  ].join('\n')
}
