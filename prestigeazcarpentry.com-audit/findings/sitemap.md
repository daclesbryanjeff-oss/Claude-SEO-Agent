# Sitemap findings: prestigeazcarpentry.com (2026-12-16)

Score: 15/100

## Validation
| Check | Result |
|---|---|
| /sitemap.xml | FAIL 404 (application/json, 224 B) |
| /sitemap_index.xml, /sitemap, /page-sitemap.xml, /sitemap-index.xml, /wp-sitemap.xml | FAIL all 404 (curl, 2026-12-16) |
| robots.txt Sitemap directive | FAIL robots.txt is 200 with 0 bytes |
| Deprecated tags, lastmod, size limits | N/A (no file) |
| Crawl coverage | 24 pages crawled from homepage links, all 200 (sitemap_discovery.py could not run: no DNS) |

## Findings
1. High: no XML sitemap anywhere (probes above). Google must discover everything via links.
2. High: sitemap alone will not fix indexing. 22 of 24 pages declare rel=canonical = /contact; /MaranaAZ and /contact declare /about; /about declares /contact (loop). Google treats canonical as a strong signal, so listing these URLs in a sitemap while the canonicals point elsewhere is contradictory. Fix canonicals (self-referencing) before or with sitemap submission.
3. Medium: case duplicates. /Renovation vs /renovation, /HomeAdditions vs /homeadditions both 200 with identical titles and word counts. /tucsonaz also returns 200 (probe), so routing is case-insensitive and any case variant resolves; /renovation/ with trailing slash also 200. / and /home are identical (both 200). Needs self-canonical plus 301 or canonical consolidation. Sitemap lists one version only.
4. Medium: inconsistent URL naming (CamelCase, /RioRicOAZ, /FramingContractorinBensonAZ, /sahuarita lowercase without AZ). Changing URLs needs 301s; not recommended unless done carefully. Sitemap uses the live form.
5. Low: robots.txt empty, no Sitemap line, no crawl guidance.

## Location page quality gate
10 location pages (TucsonAZ, MaranaAZ, TubacAZ, NogalesAZ, GreaterPhoenixValley, VailAZ, GreenValleyAZ, RioRicOAZ, FramingContractorinBensonAZ, sahuarita). Below the 30 warning and 50 hard-stop thresholds: PASS on count.
Content: 609-708 words each (crawl-summary word_count). Crude 5-word-shingle Jaccard on raw HTML between city pages averages 0.60-0.68 (max 0.75: TucsonAZ and sahuarita pair), but this includes shared header/footer/FAQ boilerplate, so it is an upper bound on duplication, not a measured unique-content share. Recommendation: manually confirm >=60% unique body copy per page (local projects, neighbourhoods, permits/codes, photos) before adding more city pages. Titles are templated ("Framing Contractor X AZ | Residential & Commercial ...") but distinct. Do not add more city pages without unique content.

## URLs that SHOULD be in the sitemap (19)
Home (/ only), /about, /contact, /OurProjects, /FrequentlyAskedQuestions, /CustomHomeFraming, /commercialframing, /renovation, /homeadditions, and the 10 city pages above.
Excluded: /home (duplicate of /), /Renovation, /HomeAdditions (case duplicates), /privacy, /terms (optional; add if desired; they are canonical-confused like the rest).
Ready file: fixes/06-sitemap.xml (no lastmod; add real dates only if known per page). Count: 19 URLs, validated as well-formed XML.

## Deployment (GoHighLevel)
GHL funnels/websites generate sitemaps through the site's SEO settings; if auto-generation is unavailable, upload the file/ host it at /sitemap.xml via the builder's file option or a Cloudflare Worker/redirect rule (TO CONFIRM which the account supports). Then submit in Google Search Console and Bing Webmaster Tools.

## robots.txt suggestion
```
User-agent: *
Allow: /

Sitemap: https://prestigeazcarpentry.com/sitemap.xml
```
(Do not block /home or case variants via robots; use canonical/301 so signals consolidate.)

## What works
All 24 crawled URLs return 200; www -> apex 301 works; site is small and fully linked from the homepage.
