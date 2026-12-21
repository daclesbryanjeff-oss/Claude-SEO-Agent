# Sitemap

Score: 75

## What works
- Valid urlset XML at /sitemap.xml returns 200, declared in robots.txt.
- 5 URLs, all on https://www host, all returned 200 and canonical-match in crawl; no noindex/redirected/404 URLs listed.
- Crawl found no indexable page missing from the sitemap (only /house-cleaning 404 outside it).

## Findings

### 1. [Medium] lastmod stale (2024-09-11 / 2024-12-11)
lastmod values are over 2 years old as of 2026-12-21 (about-us, reviews: 2024-09-11; home, carpet, floor: 2024-12-11). Suggests no content updates; weak freshness signal.
- Fix: Update content and let Duda refresh lastmod; do not fake dates.
- Effort: Medium | Surface: Codebase/CMS | Verify: Re-read sitemap.xml after edits.

### 2. [Low] priority 1.0 on every URL and changefreq=monthly
All five <priority> 1.0; Google ignores priority/changefreq, so no impact but no differentiation.
- Fix: Ignore or let Duda defaults stand.
- Effort: Low | Surface: Codebase/CMS | Verify: n/a

### 3. [Low] Homepage <loc> lacks trailing slash
Sitemap lists https://www.extratouchcleaningspecialist.com while canonical/links use .../ ; equivalent for root path, harmless.
- Fix: None.
- Effort: Low | Surface: Codebase/CMS | Verify: n/a

### 4. [High] Coverage gap: no service/location pages to list
Business serves 12 areas and 12+ service types but sitemap/site has only 5 URLs; missing: individual service pages (stain removal, flood restoration, tile & grout, air duct/dryer vent, hardwood, carpet stretching/repair), city pages (Sandy, Draper, Midvale, Cottonwood Heights), FAQ, contact page, privacy/terms.
- Fix: Create the pages and add to sitemap (Duda auto-adds).
- Effort: High | Surface: Codebase/CMS | Verify: sitemap URL count.

### 5. [Info] sitemap_index.xml in raw/ and llms.txt are platform-generated
llms.txt lists same 5 pages with descriptions (Duda auto). No image sitemap; not needed.
- Fix: None.
- Effort: Low | Surface: Codebase/CMS | Verify: n/a

## Notes
- sitemap_discovery.py not run (DNS); validated by reading raw/sitemap.xml and cross-checking crawl-summary.json.
- Score is a judgement on 5-URL file quality; no GSC data on indexed counts.
