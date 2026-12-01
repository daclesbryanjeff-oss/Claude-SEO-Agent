# Sitemap Findings: qolshomecare.com (2026-12-01) Score: 82/100

## Validation
| Check | Result |
|---|---|
| Valid XML urlset, 200, application/xml | Pass (29 URLs, 2,156 bytes) |
| Limits (50k URLs / 50MB) | Pass; index not needed |
| URL status | Pass: 29/29 return 200, no redirects |
| Canonical match | Pass: all self-canonical, no noindex |
| Coverage vs crawl | Pass: sets identical (0 orphans, 0 missing) |
| robots.txt Sitemap directive | Pass |
| priority/changefreq | Not used (good) |
| lastmod | Fail: 0/29 |
| Duplicates / cross-host | None |

## Findings
1. **Medium - No lastmod** on any URL. Fix: real per-page change dates from CMS/build. Effort Low, Codebase/CMS. Verify: grep -c '<lastmod>' = 29 with varied dates.
2. **Medium - Location coverage gap**: 4 location pages (sun-city, surprise, goodyear, peoria) vs 9 areaServed cities; Sun City West, Avondale, Litchfield Park, Buckeye, Glendale have no page (/locations/ and /locations/sun-city-west/ 404). Quality gate: 4 is well under 30 (warn) and 50 (stop). Pages are 487-638 words with unique titles/H1; roughly 10 shared text blocks per page pair (partly boilerplate), so manually confirm 60%+ unique before cloning. Add pages only with real local content; add a /locations/ hub if expanding. Effort Medium, Codebase/CMS.
3. **Low - No image sitemap**: optional on a 29-page site; fix missing alt first. Effort Low.
4. **Low - www returns 200** (canonical to apex). Add a 301. Effort Low, Hosting/DNS.
5. **Info**: sitemap has no Last-Modified header (ETag only); fine. Single file suffices.

## Notes
Sitemap discovery script unusable (no DNS); used raw corpus and curl spot checks. Search Console status unverified.
