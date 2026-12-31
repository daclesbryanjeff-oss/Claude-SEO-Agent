# Technical SEO findings: fourwallselectric.com (2026-12-31)

Score: 66/100 (judgement-based)

## What works
- robots.txt allows all crawlers, including AI crawlers, and declares the sitemap
- Sitemap: 30 URLs, all 200 in the crawl; all prerendered and rendered canonicals are self-referencing and meta robots is index, follow
- Prerendered content matches the rendered DOM; one H1 per page
- https://www 301s to the apex; TLS connections succeeded with verification on
- Width=device-width viewport, lang=en, no horizontal overflow on the mobile pages tested
- No orphan sitemap URLs; internal links use trailing-slash absolute URLs
- Hashed JS/CSS assets are compressed and cached for a year (immutable)
- page_checks on 7 sampled sitemap pages: no Critical or High findings

## Findings

### [High] Site-linked /service-areas/ does not exist (renders a 404, returns 200)
21 of 30 sitemap pages link to https://fourwallselectric.com/service-areas/ in both prerendered and rendered HTML, as a CTA inside <main> (about: 'Explore Our Service Areas'; electrical-repair: 'View All Service Areas'). Home does not link it. A browser visit renders H1 '404' / 'Page not found'. curl/Googlebot get HTTP 200, a 4,107-byte prerender of that 404 page with meta robots 'index, follow', the home title and canonical '/'. It is not in the sitemap.

Fix (Medium, Codebase/CMS): Publish a real /service-areas/ hub (listing the 9 city pages, self-canonical, add to sitemap), or repoint the 21 CTAs to existing city pages or /contact/. A hub is preferable.
Verify: curl -sA Googlebot https://fourwallselectric.com/service-areas/ shows a real H1 and self-canonical; browser shows no '404'.

### [High] Soft 404: unknown URLs return 200, indexable, canonicalised to home
/this-page-does-not-exist/ returns HTTP 200 (7,501 bytes) to curl and Googlebot UAs with the home title, meta robots 'index, follow' and canonical https://fourwallselectric.com/. In the browser it renders '404' with the same title, robots and canonical. Paths with a file extension (/favicon.ico, /missing.jpg, /indexnow.txt) do return a real 404.

Fix (Medium, Hosting/DNS): Return HTTP 404 for unmatched routes (GHL AI Studio routing, or a Cloudflare Worker that checks paths against a route list). If the platform cannot set the status, make the not-found view emit noindex and remove the home canonical, in both the served HTML and the rendered DOM.
Verify: curl -s -o /dev/null -w '%{http_code}' https://fourwallselectric.com/zzz-test/ returns 404.

### [High] Very heavy images: home transferred about 16.6 MB on a mobile viewport
Playwright, Pixel 5 profile, one load, third-party hosts blocked: home 16.6 MB over 61 responses; largest is a 2.15 MB PNG (1254x1254) on assets.cdn.filesafe.space, then 1200x1200 PNGs of 1.49, 1.49, 1.25 and 1.05 MB. /electrician-peoria-az/ 5.4 MB, /our-work/ 4.1 MB. This is an LCP and data-use risk; lab LCP elements were mostly the H1, and no field data was obtained.

Fix (Medium, Codebase/CMS): Convert photos to WebP/AVIF, serve srcset sized to rendered width, lazy-load below-fold and carousel slides. Target well under 2 MB per page.
Verify: DevTools network total for / on mobile under 2 MB; no image over about 200 KB.

### [Medium] No-slash, wrong-case, /index.html and double-slash variants are 200 shells instead of redirects
/about, /About/, /ABOUT/, /index.html and //about/ return 200 with the 7.5 KB shell (home title, canonical '/') to curl and Googlebot UAs; /about/ returns the 36.6 KB prerender with self-canonical. In the browser /about renders the About page and JS sets canonical to /about/, so raw and rendered canonicals conflict. Internal DOM links all use the trailing-slash form; exposure is from external links and typed URLs.

Fix (Low, Hosting/DNS): 301 to the lowercase trailing-slash URL (and /index.html to /) with Cloudflare Redirect Rules or a Worker.
Verify: curl -sI https://fourwallselectric.com/about returns 301 to /about/.

### [Medium] Lab layout shift in hero on service/city pages (CLS 0.09-0.12)
Mobile lab load: /electrician-peoria-az/ CLS 0.119 in two runs (hero button group 'div.mt-10 flex flex-col' moves 526 to 496 px at about 1.1 s); /electrical-repair/ 0.093 (same group changes height 94 to 123 px); home 0.044. Lab only, with Google Fonts and third parties blocked, which may change the value. Field CLS unknown.

Fix (Medium, Codebase/CMS): Reserve the final height of the hero text/button block (font fallback metrics, fixed min-height) and re-measure with PageSpeed Insights.
Verify: Lighthouse mobile CLS <=0.1 on the city and service templates; check CrUX if available.

### [Medium] Images lack width/height attributes
Rendered DOM: 37/37 images on home, 16/16 on service and city pages, 25/25 on /our-work/ lack a width or height attribute. page_checks flags images-missing-dimensions on all 8 sampled files. CSS may reserve space for some, so this is not proof of each image shifting. page_checks also reports the first image lazy-loaded on /contact/.

Fix (Medium, Codebase/CMS): Add width and height (or CSS aspect-ratio) to all img tags; do not lazy-load the first/above-fold image.
Verify: page_checks.py reports no images-missing-dimensions.

### [Medium] No security response headers
Responses for / and /about/ carry no Strict-Transport-Security, Content-Security-Policy, X-Content-Type-Options, X-Frame-Options/frame-ancestors, Referrer-Policy or Permissions-Policy (curl -D, served via Cloudflare). access-control-allow-origin: * is set on the cached shell.

Fix (Low, Hosting/DNS): Add the headers with Cloudflare Transform Rules; enable HSTS in Cloudflare after confirming HTTPS on all hostnames. Start CSP in report-only mode because of GTM, Maps and the booking/form embeds.
Verify: curl -sI https://fourwallselectric.com/ shows HSTS, X-Content-Type-Options, Referrer-Policy and frame-ancestors.

### [Medium] Thin and near-duplicate indexable pages
/our-work/ has 137 rendered words and /blog/ 238. The audit context records 71-92% sentence overlap among the 9 city pages and two blog posts that repeat the intent of the Sun City and Glendale city pages (overlap not re-measured in this technical pass; see content findings).

Fix (High, Codebase/CMS): Add project descriptions to /our-work/; differentiate city pages with real local job detail; refocus the two blog posts on distinct questions.
Verify: Each city page has substantial unique main content; blog posts target different queries.

### [Low] Small tap targets (19-20 px high text links)
Pixel 5 lab: nine 'Learn More' links 94x20 px and footer city/service links 19 px high; 79 of 120 interactive elements on home are under 24 px in width or height (includes carousel dots 32x10). WCAG 2.2 spacing exceptions were not evaluated.

Fix (Low, Codebase/CMS): Give text links and carousel dots at least a 24x24 px hit area (48x48 preferred).
Verify: Lighthouse tap-target audit passes.

### [Low] Meta descriptions and several titles are long
page_checks flags meta-description-too-long on all 8 sampled files (home 170 characters); title-too-long on /electrical-repair/, /our-work/ and the sampled blog post. Expect truncation in results.

Fix (Low, Codebase/CMS): Trim descriptions to about 150-160 characters and titles to about 60.
Verify: page_checks.py shows neither finding.

### [Low] Weak internal linking to /our-work/ and blog posts
No sitemap URL is orphaned, but /our-work/ and each blog post receive inbound links from only one other page (/our-work/ from home 'View Our Work'; the posts from /blog/).

Fix (Low, Codebase/CMS): Link /our-work/ from the global nav/footer and service pages; link each post from its related city/service page and back.
Verify: Each has 3 or more inbound linking pages.

### [Low] BlogPosting markup has no datePublished/dateModified
Both blog prerendered files contain BlogPosting JSON-LD with neither property.

Fix (Low, Codebase/CMS): Add the real publish and modified dates (TO CONFIRM with owner/CMS).
Verify: Rich Results Test shows both dates.

### [Low] Sitemap lastmod is identical on all 30 URLs
Every entry has lastmod 2026-09-17; accuracy cannot be verified from the sitemap alone.

Fix (Low, Codebase/CMS): Emit per-page modification dates only when content changes.
Verify: lastmod values change with page edits.

### [Low] No IndexNow evidence
No IndexNow reference found in the home HTML and /indexnow.txt is 404. Keys use arbitrary filenames, so this does not prove it is unused.

Fix (Low, Hosting/DNS): Enable Cloudflare Crawler Hints, or publish a key file and submit changed URLs.
Verify: Bing Webmaster Tools IndexNow report shows submissions.

### [Info] Prerender vs client render: content equivalent (low cloaking risk); browser raw HTML is one generic shell
On all 31 crawled URLs, body text, H1-H3 headings and image counts in the prerendered HTML match the Playwright-rendered DOM (cookie dialog, script and noscript excluded). Canonical, title and robots match on sitemap URLs; JSON-LD was identical on the 5 pages compared. No inline-style or sr-only hidden text found in the prerender. Googlebot UA and curl get the same size home page (49,143 bytes). Requests with Sec-Fetch-Dest: document get a 7.5 KB shell, identical for / and /about/, with home title, canonical '/' and a noscript list of 11 links; JS then renders the correct page. Non-JS clients sending those headers see home metadata on every URL. Note a test UA is not a verified Googlebot.

Fix (Low, Hosting/DNS): Keep prerender and app content in sync. Ask the platform to serve per-URL metadata in the shell. Confirm in Search Console URL Inspection that Google sees the prerender with the self-canonical.
Verify: URL Inspection on a service and city page shows the expected canonical and content.

### [Info] HTTP to HTTPS redirect not verified
The sandbox proxy returns 405 for plain HTTP, so http://fourwallselectric.com/ and http://www could not be tested. https://www redirects 301 to the apex (verified).

Fix (Low, Hosting/DNS): Check from an ordinary network that both http hosts 301 in one hop to https://fourwallselectric.com/.
Verify: curl -sI http://fourwallselectric.com/ returns 301 to https.

## Notes
- Hreflang: not applicable (single language, none declared).
- Category status: Crawlability FAIL (soft 404s); Indexability PARTIAL; Security PARTIAL; URL structure PARTIAL; Mobile PASS with tap-target issues; Core Web Vitals AT RISK (lab only); Structured data PASS with minor gaps; JS rendering PASS; IndexNow not detected.
- Limitations: bundled URL fetchers (transport_check, sitemap_discovery) unusable (no local DNS); TLS certificate details and HTTP redirects not checked; no CrUX/PSI/GSC data, so INP and field LCP/CLS are unknown.
- Browser renders used system Playwright with its default launch settings, outside the bundled renderer.
- /ai-info/ is visibly addressed to AI assistants and linked site-wide; no hidden text or manipulative instructions were seen in the keyword scan of it.
