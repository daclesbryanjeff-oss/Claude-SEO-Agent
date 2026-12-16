# Technical SEO Findings: prestigeazcarpentry.com (2026-12-16)

**Technical score: 38/100** (On-Page is scored separately in onpage.md).
Scope note: no local DNS, so `transport_check.py`, `sitemap_discovery.py` and `render_page.py` were not run. Evidence is the saved corpus (24 pages, all 200) plus live `curl` through the proxy. `page_checks.py --file ... --base-url` was run on all 24 raw HTML files. Plain http:// could not be tested. The chat widget, forms and analytics hosts were blocked in our render, so their absence is not treated as a site defect.

| Category | Status |
|---|---|
| Crawlability | FAIL (empty robots.txt, no sitemap) |
| Indexability | FAIL (canonical misconfiguration on 24/24 pages) |
| Security headers | FAIL (none of the 6 standard headers present; HTTPS itself works) |
| URL structure | FAIL (case/slash/home duplicates, inconsistent naming) |
| Mobile | PASS (viewport present on all pages; touch targets not measured) |
| Core Web Vitals (source) | WARN (758KB homepage HTML, lazy-loaded LCP image, no image dimensions; no field data) |
| Structured data | WARN (JSON-LD on 15/24 pages; see schema findings) |
| JS rendering | PASS (server HTML equals rendered DOM for title, H1, canonical, JSON-LD) |
| IndexNow | N/A (not configured; low value for Google-focused local site) |

## Critical

### 1. Canonical misconfiguration on 24 of 24 crawled URLs
Every page has exactly one `<link rel="canonical">`, but it points to the wrong URL (verified in server HTML, `raw/pages/*.raw.html`):

| Canonical target | Pages (count) |
|---|---|
| `/contact` | 22: `/`, `/home`, `/about`, `/CustomHomeFraming`, `/commercialframing`, `/renovation`, `/Renovation`, `/homeadditions`, `/HomeAdditions`, `/OurProjects`, `/TucsonAZ`, `/TubacAZ`, `/NogalesAZ`, `/GreaterPhoenixValley`, `/VailAZ`, `/GreenValleyAZ`, `/RioRicOAZ`, `/FramingContractorinBensonAZ`, `/sahuarita`, `/FrequentlyAskedQuestions`, `/privacy`, `/terms` |
| `/about` | 2: `/MaranaAZ`, `/contact` |

Tally: 22 URLs canonicalise to `/contact`, 2 URLs (`/MaranaAZ`, `/contact`) canonicalise to `/about`. Not one page is self-canonical (only the `/about` loop target remains unaffected by it being the destination of 2 pages). `/about` -> `/contact` and `/contact` -> `/about` form a canonical loop. Page_checks flags `canonical-points-elsewhere` (High) on 24/24.

**Indexing impact.** Canonical is a strong hint. Google will likely treat the pages as duplicates of `/contact` and drop them from the index, or pick its own canonical when the hint conflicts with content. The service pages, all 9 city pages and the homepage have distinct titles and 500 to 1,074 words each, so they are not true duplicates, which is why Google may override. That override is unreliable: expect most of the 24 URLs to show as "Duplicate, Google chose different canonical" or "Alternate page with proper canonical tag" in Search Console. Because of the loop, `/about` and `/contact` can be dropped as well. The local-SEO city landing pages (Marana, Vail, Tubac, Nogales, Green Valley, Rio Rico, Benson, Sahuarita, Phoenix) cannot rank for their terms while canonicalised away. This is the single largest ranking blocker on the site.

**Probable cause.** Only one canonical tag is emitted per page, so it is a page-level value, not a duplicate injection. Pages were likely cloned in GoHighLevel from one source page whose canonical was set, and the value carried over. `/MaranaAZ` and `/contact` hold `/about`, which suggests a different clone source.

**Fix (GoHighLevel).** Do this per page, 24 times:
1. Sites > Websites > open the site > Pages > click the page's gear/Settings icon (or open the page builder and use Settings).
2. Open the **SEO & Meta Tags** tab. Look for a Canonical URL field (field name TO CONFIRM; GHL has moved it between releases) and set it to the page's own URL, e.g. `https://prestigeazcarpentry.com/TucsonAZ`, or clear it so the platform emits a self-referencing canonical.
3. If there is no such field, check **Custom Code > Head tracking code** at page level and at Site Settings level for a hand-pasted `<link rel="canonical" ...>` and delete it. (A platform-generated tag would otherwise be duplicated; we saw exactly one.)
4. Save and Publish each page. Self-canonical targets, using the preferred host `https://prestigeazcarpentry.com`:
   `/` (or `/home`, see #5), `/about`, `/contact`, `/OurProjects`, `/CustomHomeFraming`, `/commercialframing`, `/renovation`, `/homeadditions`, `/TucsonAZ`, `/MaranaAZ`, `/TubacAZ`, `/NogalesAZ`, `/GreaterPhoenixValley`, `/VailAZ`, `/GreenValleyAZ`, `/RioRicOAZ`, `/FramingContractorinBensonAZ`, `/sahuarita`, `/FrequentlyAskedQuestions`, `/privacy`, `/terms`.
5. For the case and home duplicates, set the canonical of `/Renovation` to `/renovation`, of `/HomeAdditions` to `/homeadditions`, and of `/home` to `/` (or the reverse, consistently). Better still, delete the duplicate pages and 301 them (see #5).
6. Verify: `curl -s https://prestigeazcarpentry.com/TucsonAZ | grep -o '<link rel="canonical"[^>]*>'` for every URL; then Search Console > URL Inspection > Request indexing for the homepage, 4 service pages, 9 city pages, about and contact. Expect re-processing over days to weeks.

## High

### 2. robots.txt is empty (200, 0 bytes)
`curl -I /robots.txt` returns 200, content-type text/plain, content-length 0 (also `raw/robots.txt` is 0 bytes). Crawling is not blocked (an empty file means allow all), but there is no Sitemap directive and no crawler policy. GHL lets you set this: Sites > Websites > Settings > SEO (or Site Settings > "Robots.txt"; TO CONFIRM exact label). Recommended content:
```
User-agent: *
Allow: /

Sitemap: https://prestigeazcarpentry.com/sitemap.xml
```
Add AI-crawler directives only if the owner decides on a policy.

### 3. No XML sitemap
`/sitemap.xml` returns 404 (application/json body, 224 bytes) and `/sitemap_index.xml` returns 404 (HTML, 377 bytes). GHL can generate one: Sites > Websites > Settings > SEO/Sitemap toggle "Generate sitemap" (TO CONFIRM label; the setting is per website, and pages must have "Include in sitemap" enabled). After enabling, confirm `https://prestigeazcarpentry.com/sitemap.xml` returns 200 XML, then submit it in Search Console and Bing Webmaster Tools. Only self-canonical, indexable URLs (the 21 canonical-correct pages) should be listed, never the case or `/home` duplicates. Mitigating fact: all 24 pages are reachable in 1 click from the homepage, so discovery is not at risk today. The sitemap matters mostly as a canonical/indexing signal.

### 4. No security headers
`curl -sSI` on `/`, `/CustomHomeFraming` and www shows none of: Strict-Transport-Security, Content-Security-Policy, X-Frame-Options (or frame-ancestors), X-Content-Type-Options, Referrer-Policy, Permissions-Policy. HTTPS and HTTP/2 work, and the 301 is served over HTTPS. HSTS absence means the http->https hop cannot be pinned (http:// could not be tested from this sandbox). These headers are set at the platform/CDN level. GHL does not expose them directly; they can be added with a Cloudflare Transform Rule only if the owner controls the Cloudflare zone, which is unlikely on GHL's managed domains. Realistic action: raise as Low-effort-if-possible, otherwise accept as platform limitation. Not a direct ranking factor.

## Medium

### 5. Duplicate URLs: case variants, /home vs /, trailing slash
Confirmed with curl (all 200, no redirect, no canonical consolidation):
- `/` and `/home`: 200 / 200, 758,205 vs 758,200 bytes; same title, description and content. The site nav ("Home") and 3 other links point to `/home` (122 internal links to `/home`, only 2 to `/`).
- `/Renovation` (533,715 B) and `/renovation` (533,696 B), both 200. Links: 28 to `/Renovation`, 50 to `/renovation`.
- `/HomeAdditions` (572,123 B) and `/homeadditions` (572,101 B), both 200. Links: 28 and 50.
- `/about/` with trailing slash also returns 200 (no redirect).
Both case variants share an identical title and meta description (page_checks and crawl), and both canonicalise to `/contact`. Fix: in GHL keep one page per service, delete the duplicate page (or change its path), then add 301 redirects: Sites > Websites > Settings > Redirects (URL Redirects). `/Renovation` -> `/renovation`, `/HomeAdditions` -> `/homeadditions`, `/home` -> `/`. Update the homepage "Learn More" tiles, which link to `/Renovation` and `/HomeAdditions`, and the nav "Home" link to point to the surviving URLs. Verify with `curl -sI`.

### 6. 404 handling
`/nonexistent-page-xyz` returns a true HTTP 404 with `x-robots-tag: noindex` and a `<meta name="robots" content="noindex">`, so it is not a soft-404. However the body is a bare page that does `<meta http-equiv="refresh" content="0;url=https://www.prestigeazcarpentry.com/">` plus `location.replace`, so users are bounced to the www host homepage with no explanation (and www then 301s to the apex). This is acceptable for search engines but poor UX. `/favicon.ico` also returns 404 (the site declares an icon via `<link rel="icon">` to filesafe.space, so no impact). Fix: in GHL set a custom 404 page if available (Settings > Domains/Website > 404 page; TO CONFIRM). Low severity.

### 7. www to apex redirect: PASS
`https://www.prestigeazcarpentry.com/` returns 301 to `https://prestigeazcarpentry.com/` (single hop, HTTPS to HTTPS). http:// not testable here.

### 8. Page weight and Core Web Vitals risk (source inspection only; no field data)
- Homepage server HTML 758 KB uncompressed (about 85.8 KB over the wire with brotli). Inner pages 400 to 580 KB raw. Of the homepage HTML, about 561 KB is inline script/style: a 253 KB inline JSON state blob (`["ShallowReactive",...]`), a 192 KB inline stylesheet, a 32 KB media-query block. These are GHL builder output and cannot be trimmed in the editor.
- The first content image has `loading="lazy"` on 24/24 pages (page_checks `first-image-lazy-loaded`), which delays LCP. It is the same hero PNG (`69bc15150a31c717fe2cab2e.png`). Fix: in the GHL image element settings, disable lazy loading on the hero/first image (TO CONFIRM that the option exists; otherwise use a background image).
- 24/24 pages have images without width/height (`images-missing-dimensions`); the OurProjects page has 23 such images; CLS risk. Note the crawl records natural sizes; set dimensions in the builder where possible.
- DOM is moderate: homepage 1,521 nodes, max depth 33 (`deep-dom` on home and contact).
- Cache: `cache-control: max-age=60, stale-while-revalidate=30, stale-if-error=1800` on HTML (short by design for a builder; acceptable). Brotli is on. Static assets are served from GHL/filesafe CDNs; cache headers on those were not measured.
- Render time recorded in crawl: 6.2 to 6.8 s for the homepage in a proxied sandbox with some hosts blocked. Not a valid LCP measure. PSI keyless quota was exhausted, so no lab/field numbers are claimed. Recommend running PageSpeed Insights manually once canonical fix is done.

### 9. Console errors
Crawl recorded 13 console errors on the homepage, 12 on /contact and 7 on every other page. All but one are `net::ERR_TUNNEL_CONNECTION_FAILED`, which is the sandbox blocking leadconnector, GTM and Cloudflare hosts, not a site defect. One homepage error is a genuine `404 (Not Found)` on an unidentified subresource; resource URL was not captured. Re-check in Chrome DevTools on a normal network.

### 10. Internal link depth: PASS
Recomputed from `internal_link_edges` (553 unique edges): all 23 non-home URLs are at depth 1 from `/` via the sitewide nav and footer, and every page receives 23 to 24 internal links from distinct pages (service/city pages receive 76 link instances each). No orphans. Weakness: the "Home" link and logo-type links go to `/home` rather than `/`, and `/` itself receives only 2 links. External links: only 2 (Google Maps short link, Facebook profile).

## Low

### 11. URL structure and naming
14 of 24 URLs contain uppercase (page_checks `url-uppercase`). Mixed conventions: `/CustomHomeFraming`, `/commercialframing`, `/OurProjects`, `/FrequentlyAskedQuestions`, city pages `/TucsonAZ`, `/RioRicOAZ` (stray capital "O"), `/FramingContractorinBensonAZ` (only city page with the keyword prefix, missing hyphens), `/sahuarita` (lowercase, no state suffix) and `/GreaterPhoenixValley`. Recommended convention: lowercase, hyphenated: `/custom-home-framing`, `/commercial-framing`, `/renovation`, `/home-additions`, `/tucson-az`, `/rio-rico-az`, `/benson-az`, `/sahuarita-az`, `/our-projects`, `/faq`. Changing slugs is only worthwhile together with the redirects and canonical fix; do it in one change window with 301s from every old URL, and update nav. Because nothing is indexed yet (canonicals), a slug cleanup now carries the least risk.

### 12. Other page_checks results (24 pages)
`links-without-text` 24/24 (the Facebook icon link `facebook.com/profile.php?id=61586205973539` has no label), `wide-dom-node` 24/24 (`<head>` is the widest element, due to the inline blobs), `heading-level-skip` on 4 pages, `generic-anchor-text` on 2 (the four "Learn More" tiles on the homepage). `noindex-header` and `charset-mismatch` could not be evaluated for the file mode runs (no headers supplied); live headers show no noindex on content pages and charset utf-8. No meta robots tags on any page (indexable by default).

### 13. Structured data and contact data (cross-reference)
JSON-LD present on 17 of 24 URLs (none on /about, /OurProjects, /contact, /FrequentlyAskedQuestions, /privacy, /terms, which is 6 pages without; 18 with; see crawl). Corrected count: 24 URLs minus 6 = 18 with JSON-LD. Two phone numbers: tel link `tel: (520) 445-5824` (text shows `(520) 675 5151`) versus schema/JSON-LD and other links `+1-520-675-5151`; the homepage's tel href disagrees with its visible text. Note one is malformed: `tel: (520) 445-5824` has a space and parentheses. Defer schema validation to the schema specialist.

### 14. llms.txt
`/llms.txt` returns 200 with 0 bytes. An empty file is harmless but pointless; either populate or remove. No ranking impact.

## What works
- HTTPS with HTTP/2 on apex and www, www 301s to apex in one hop.
- Server-side rendered: raw HTML and rendered DOM agree on title, H1s, canonical and JSON-LD for all 24 pages, so no JS-rendering indexing risk.
- All 24 pages return 200 and are 1 click from home; no broken internal links (every internal edge target is a crawled 200 page).
- Real 404 status with noindex on missing URLs; brotli compression; viewport meta on every page; lang="en" on every page; no mixed content; no meta robots noindex on content pages.
- Distinct titles and descriptions on all pages except the case-duplicate pairs and `/` vs `/home`.

## Prioritised action list
1. (Critical) Fix canonicals on all 24 pages (per-page self-referencing), then request indexing.
2. (High) Enable GHL sitemap, publish robots.txt with Sitemap line, submit in Search Console.
3. (Medium) Delete/redirect `/home`, `/Renovation`, `/HomeAdditions`, trailing slash; fix nav links.
4. (Medium) Disable lazy loading on the hero image; add image dimensions.
5. (Low) Slug naming, 404 page, security headers if platform allows, tel link fix.
