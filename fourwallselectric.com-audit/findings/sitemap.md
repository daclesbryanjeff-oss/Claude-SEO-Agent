# Sitemap findings: fourwallselectric.com (2026-12-31)

Score: 74/100 (judgment score)

## Checks
| Check | Result |
|---|---|
| XML format and size limits | Pass |
| Status codes (30 URLs) | Pass, all 200 |
| Canonical and robots meta agreement | Pass |
| robots.txt Sitemap line | Pass |
| priority/changefreq | Pass, absent |
| lastmod accuracy | Unverified, 27 of 30 identical |
| Missing pages vs crawl | Only /service-areas/ (soft 404, should not be listed as is) |
| Extra pages (404/redirect) | None |
| Image sitemap | Absent |
| City page quality gate | Fail on uniqueness (9 pages, below the 30-page count warning) |

## Findings

### [High] Nine city pages are near-duplicates (doorway risk)
After replacing city names, pairwise shared sentences in prerendered main content are 89-96% (median 93%); words in sentences found on no other city page: Glendale 14%, Carefree 18%, the other seven 4-8%. All are below a 60% unique gate. The audit context's separate measure (71-92%, median 83%) is lower because of method, and points the same way. 9 pages is under the 30-page warning count.
- Fix (High, Codebase/CMS): Do not add more city pages. Give each kept page real local material (completed jobs, photos, permit or utility notes, local reviews) that is TO CONFIRM with the owner; consolidate and 301 any city with nothing specific to say.
- Verify: Rerun the sentence comparison on main content; each city page reaches 60% or more unique.

### [High] /service-areas/ is linked sitewide but is a soft 404
https://fourwallselectric.com/service-areas/ returns HTTP 200, visible body '404 Oops! Page not found', homepage title, canonical '/', robots 'index, follow'. The crawl found links to it from 21 pages. It is correctly absent from the sitemap.
- Fix (Medium, Codebase/CMS): Either build a real service-areas hub (self-canonical, unique content, links to the city pages, then add to sitemap) or remove the links and return 404 or 301.
- Verify: curl -A Googlebot -I the URL: 200 with real content, or 301/404; no internal link to a 404 page.

### [High] Unknown and no-trailing-slash URLs return 200 with the homepage canonical
/this-page-does-not-exist/, /electrician-zzz-az/, /blog/nope/, /foo, /about and /electrician-peoria-az all return 200 with a 7,501-byte shell, homepage title and H1, canonical '/', 'index, follow' (Googlebot and Chrome user agents). The listed slash URLs are unaffected.
- Fix (Medium, Hosting/DNS): Return a real 404 for unknown paths and 301 non-slash paths to the slash URL (platform setting, or a Cloudflare redirect/worker rule).
- Verify: curl -I /about returns 301 to /about/; an unknown path returns 404.

### [Low] lastmod values cannot be verified and look like build dates
27 of 30 URLs share lastmod 2026-09-17; the others are /blog/ and the Glendale post (2026-10-22) and the Sun City post (2026-10-09). The blog posts show no visible date and no datePublished/dateModified, so nothing on the site corroborates any value. No history was available to prove them wrong. The live file matches raw/sitemap.xml.
- Fix (Medium, Codebase/CMS): Set lastmod only when a page's main content changes; add matching datePublished/dateModified and a visible date to blog posts. If the platform cannot do this accurately, omit lastmod.
- Verify: After editing one page, only that URL's lastmod changes.

### [Low] No image sitemap or image entries
sitemap.xml has no image: tags; /image-sitemap.xml and /sitemap-images.xml return 404. The crawl saw 54 unique image URLs, on vibe.filesafe.space and assets.cdn.filesafe.space. Images linked in HTML can still be discovered, so this is an enhancement.
- Fix (Medium, Codebase/CMS): If the platform allows, add image:image entries for real job photos (cross-host image URLs are permitted).
- Verify: sitemap.xml contains image:loc entries that return 200.

### [Info] Sitemap submission in Search Console not verified
A google-site-verification meta tag is present, but no Search Console access was available.
- Fix (Low, Off-Site Accounts): Confirm sitemap.xml is submitted and check indexed counts for the city and blog URLs.
- Verify: Search Console Sitemaps report shows Success with 30 discovered URLs.

## What works
- Valid urlset XML at /sitemap.xml (200, text/xml, 3,630 bytes, 30 URLs, no duplicates observed), far below the 50,000 URL / 50MB limits
- All 30 URLs return 200 to a Googlebot UA, are 'index, follow' and self-canonical (prerendered and rendered)
- robots.txt declares Sitemap: https://fourwallselectric.com/sitemap.xml and blocks nothing
- No priority or changefreq tags; all lastmod values are valid W3C dates
- Coverage matches the crawl: the only linked URL missing from the sitemap is the broken /service-areas/; no sitemap URL is an orphan
- https://www redirects 301 to the apex host

## Notes
- sitemap_discovery.py not run (no local DNS); checks used curl and the saved corpus.
- http-to-https redirect not tested (proxy allows HTTPS only).
- Lastmod is not uniformly 2026-09-17: three blog URLs differ.
- /sitemap_index.xml returns 404; no index is needed for 30 URLs.
- The two blog posts overlap the Sun City and Glendale city pages in intent (content category to assess).
