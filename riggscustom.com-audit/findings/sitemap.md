# Sitemap findings: riggscustom.com (2026-12-29)

Score: 68/100. Valid, complete and all 200, but 16 of its 23 URLs are canonicalised elsewhere, with no lastmod and no robots.txt reference.

## What works
- /sitemap.xml returns 200 text/xml, parses as valid XML, 23 unique URLs, 3,344 bytes (well under 50,000 URL / 50 MB limits)
- Exactly matches the 23 crawled pages; all 200, HTTPS, apex, no query strings
- No noindex or redirected URLs listed; /thank-you correctly excluded
- HTML head links the sitemap (<link rel="sitemap">)
- 8 location pages, below the 30-page warning gate

## Findings

### [High] 16 of 23 sitemap URLs canonicalise to the homepage
Sitemap asks to index URLs whose own canonical points to / (see technical Critical finding). Same root cause.
- Fix: Fix canonicals; keep the URL list unchanged, then resubmit in Search Console. (effort Low; Codebase/CMS)
- Verify: Every <loc> equals that page canonical

### [High] Location pages are near-identical (doorway risk)
Body sentences (5+ words, header/footer removed) on the 8 /locations/* pages are about 67% identical between pairs; after replacing the city name they are about 99.8% identical. Below the 60%-unique gate for location pages.
- Fix: Add genuine per-city content (real projects, photos, attributable reviews, permit or HOA notes that the business can verify), or consolidate cities with nothing distinct. Do not add more city pages until then. (effort High; Codebase/CMS)
- Verify: Pairwise city-normalised sentence overlap under 40%

### [Low] No lastmod
No <url> has <lastmod>.
- Fix: Emit accurate lastmod from real content changes only. (effort Low; Codebase/CMS)
- Verify: sitemap.xml contains accurate lastmod values

### [Low] robots.txt has no Sitemap line
robots.txt contains only Allow groups.
- Fix: Add "Sitemap: https://riggscustom.com/sitemap.xml". (effort Low; Codebase/CMS)
- Verify: curl robots.txt shows Sitemap line

### [Info] changefreq and priority are ignored by Google
All entries set both.
- Fix: Optional removal. (effort Low; Codebase/CMS)
- Verify: n/a

## Notes
- Missing URLs: none found among crawled and linked pages. Extra URLs: none.
- sitemap_discovery.py not run (no DNS); checked with saved corpus and curl. /sitemap_index.xml is 404 and not required.
- Overlap method differs from the ~55% literal figure in the audit context; both indicate templating.
