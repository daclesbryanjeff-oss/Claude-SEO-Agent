# Technical SEO findings: riggscustom.com (2026-12-29)

Score: 45/100. Crawlable, HTTPS and prerendered, but 16 of 22 non-home pages canonicalise to the homepage, unknown URLs return 200, and no security headers are sent.

| Category | Status |
|---|---|
| Crawlability | Partial: robots fine, soft 404s |
| Indexability | Fail: canonicals |
| Security | Fail: headers; TLS not verified |
| URL structure / redirects | Partial |
| Mobile | Partial: overflow, small targets |
| Core Web Vitals | Not measured (no field data); source risks only |
| Structured data | Present on 15 of 23 pages; see schema findings |
| JS rendering | Partial: shell for browser requests |
| IndexNow | Not evidenced |

## What works
- robots.txt allows all crawlers; no meta robots noindex on the 23 sitemap pages
- http->https and www->apex are 301s; query strings are canonicalised by the existing tag
- Prerendered HTML (one H1) for all 23 URLs with a Chrome user agent; a sample of them returned the same with Googlebot, Bingbot, GPTBot, ClaudeBot and PerplexityBot user agents
- The 6 /services/* pages self-canonicalise; lang, viewport and doctype present
- Asset-like missing URLs (/llms.txt, /sitemap_index.xml, /assets/nope.js, /favicon.ico) return a real 404 (the first three checked carry a custom page)
- Hashed JS asset is gzip-served with a one-year immutable cache

## Findings

### [Critical] 16 of 22 non-home pages declare the homepage as canonical
/about, /services, /gallery, /testimonials, /contact, /locations, all 8 /locations/*, /privacy-policy, /terms-and-conditions carry <link rel="canonical" href="https://riggscustom.com/"> and og:url = homepage in server HTML (raw/pages/*.raw.html) and after JS render (/about/, /About, /locations/mesa). page_checks: canonical-points-elsewhere x16. Cause (inference from /assets/index-C_u-luQ2.js): the SEO component sets canonical only when a page passes one, and only home and the six service pages do; others inherit the template default. Client-side navigation also keeps the previous value: /services/flooring -> /about left canonical = /services/flooring.
- Fix: Pass a self-referencing canonical on every route (including the city template) or derive it from the path; do not ship a homepage canonical in the base template. Regenerate the prerendered HTML and republish (GoHighLevel). Then request indexing in Search Console. (effort Low; Codebase/CMS)
- Verify: curl -s https://riggscustom.com/about | grep canonical shows /about; repeat for all 23 sitemap URLs

### [High] Unknown URLs return 200 (soft 404); any /locations/<slug> builds a location page
/zzz-not-exist-123, /services/zzz, /locations/zzz return HTTP 200 with a 2,887-byte shell titled as the homepage, canonical = homepage, no noindex. Rendered: /zzz-nope shows "404"; /locations/zzz renders a full page "HOME REMODELING IN ZZZ AZ" titled "Home Remodeling Zzz AZ | Riggs Custom Renovations". /llms.txt correctly returns 404, so the gap is extensionless paths.
- Fix: Restrict the city route to the 8 real slugs; serve status 404 with noindex for unknown paths (Cloudflare/GoHighLevel routing rule; platform support TO CONFIRM). (effort Medium; Hosting/DNS)
- Verify: curl -sI https://riggscustom.com/locations/zzz returns 404

### [Medium] Browser-style requests get an empty client-rendered shell; other requests get prerendered HTML
Adding the header "Sec-Fetch-Dest: document" (sent by real browsers) returns a 2,937-byte shell (empty #root, homepage title and canonical, even for /services/flooring). Without it the same URL returns prerendered HTML (e.g. /about 20,585 bytes), for every user agent tested. So visitors render client-side from a 641 KB JS bundle (164 KB gzipped), and crawlers see a different initial document. Whether Google receives the shell was not verified.
- Fix: Serve the same prerendered HTML to all requests (preferred), or confirm with Search Console URL Inspection that Googlebot gets the prerendered version. Ensure shell and prerender never disagree on title or canonical. (effort Medium; Hosting/DNS)
- Verify: curl -s -H 'Sec-Fetch-Dest: document' https://riggscustom.com/about contains the H1

### [Medium] Trailing-slash, case and /index.html variants serve 200 duplicates without prerender
/about/, /services/flooring/, /About, /ABOUT, //about, /Services/Flooring, /index.html, /services/flooring.html all return 200 with the 2,887-byte shell and a homepage canonical. Rendered /about/ and /About show the About page.
- Fix: 301 to the lowercase, no-slash URL at Cloudflare; self-canonicals (above) cover the rest. (effort Low; Hosting/DNS)
- Verify: curl -sI https://riggscustom.com/about/ returns 301 to /about

### [Medium] No security headers
curl -sI on / (and raw/home.headers) shows no Strict-Transport-Security, Content-Security-Policy, X-Frame-Options, X-Content-Type-Options, Referrer-Policy or Permissions-Policy.
- Fix: Add HSTS (start with a short max-age), X-Content-Type-Options: nosniff, Referrer-Policy and frame-ancestors via Cloudflare Transform Rules; introduce CSP in report-only mode first because of the third-party widgets. (effort Low; Hosting/DNS)
- Verify: curl -sI https://riggscustom.com/ lists strict-transport-security and x-content-type-options

### [Low] Horizontal overflow on mobile inner pages
At a 390 px viewport, /about, /about/, /services/flooring and /locations/mesa have scrollWidth 409. Elements past the edge include rotated decorative DIVs ("absolute -inset-4 ... rotate-3"), the toast list OL and a CTA link. Home is 390.
- Fix: Add overflow-x: clip to the section wrappers and let the CTA text wrap. (effort Low; Codebase/CMS)
- Verify: document.documentElement.scrollWidth equals 390 at 390 px width

### [Low] Images lack width and height
page_checks: images-missing-dimensions on all 23 pages (home 27 of 28). Lab CLS was 0 in an unthrottled headless run, so shift is a risk, not a measured problem. LCP element on several pages is a CSS background DIV or a vibe.filesafe.space image, discovered only after JS when the shell is served.
- Fix: Set width/height (or aspect-ratio); preload the hero image; do not lazy-load it. No field CWV data available. (effort Medium; Codebase/CMS)
- Verify: page_checks.py reports no images-missing-dimensions

### [Low] Small tap targets in footer links
Headless 390 px run: footer text links (Services, Gallery, city names) render under 24 px tall.
- Fix: Add vertical padding so targets are at least 24 px (48 px preferred). (effort Low; Codebase/CMS)
- Verify: Footer link boxes are >=24 px tall

### [Low] /thank-you is indexable with homepage metadata
Route exists in the JS bundle; curl /thank-you returns 200 shell, homepage title and canonical, no robots noindex (rendered H1 "Thanks!").
- Fix: Set noindex and its own title. (effort Low; Codebase/CMS)
- Verify: Rendered /thank-you has meta robots noindex

### [Low] http://www takes two redirects
http://www.riggscustom.com/ -> 301 https://www.riggscustom.com/ -> 301 https://riggscustom.com/.
- Fix: Redirect directly to the https apex. (effort Low; Hosting/DNS)
- Verify: curl -sI http://www.riggscustom.com/ Location is https://riggscustom.com/

### [Info] IndexNow not evidenced
No IndexNow key or submission was observed; a key file at an unknown name cannot be ruled out.
- Fix: Optionally submit URLs via IndexNow after the canonical fix. (effort Low; Hosting/DNS)
- Verify: Bing Webmaster Tools shows IndexNow submissions

### [Info] No llms.txt and no AI-crawler rules
/llms.txt is 404; robots.txt has no AI-specific tokens, so AI crawlers are allowed by the * group.
- Fix: No action needed for crawl access; llms.txt is optional. (effort Low; Codebase/CMS)
- Verify: n/a

## Notes
- transport_check.py and sitemap_discovery.py not run (no local DNS); TLS certificate, protocol versions and expiry NOT verified (the session proxy terminates TLS).
- No Search Console, CrUX or PSI data used; indexation status of the affected pages is unknown.
- raw_html_bytes=2937 in crawl-summary.json is the browser shell; the *.raw.html files are the prerendered response given to curl.
- JSON-LD exists only on home, service and location pages; Review nodes are first-party (self-serving, not eligible for review stars). See the schema findings.
- Headless renders had leadconnectorhq and analytics hosts blocked by this environment.
