# Technical SEO

Score: 70 - Clean crawl: 5/5 sitemap pages 200, self-canonicals, HSTS, SSR HTML, viewport+lang ok. Deductions: broken nav-adjacent link to /house-cleaning (404), apex host TLS failure (to verify), missing security headers beyond HSTS/nosniff, schema only on home, og:image host typo.

## What works
- All 5 sitemap URLs return 200 with self-referencing canonicals and no robots meta noindex (crawl-summary.json).
- Server-rendered: raw vs rendered HTML near-identical (e.g. home raw 240,850B vs rendered 231,340B; same H1 counts; JSON-LD in raw HTML).
- HTTPS with HSTS (max-age=31536000; preload) and X-Content-Type-Options nosniff on www (curl -I).
- viewport 'initial-scale=1, minimum-scale=1, maximum-scale=5, viewport-fit=cover' (zoom allowed) and lang=en on all pages.
- robots.txt allows all crawling and declares sitemap; 404 returns a true HTTP 404.
- Hero image preloaded with fetchpriority=high; prerender speculation rules present.

## Findings

### 1. [High] Broken internal link: homepage 'Floor & Vent Cleaning' card links to /house-cleaning (404)
home.html contains <a href=/house-cleaning> text 'Floor & Vent Cleaning'; curl -I returns HTTP/2 404 (Duda dmPageNotFound, canonical /dmPageNotFound). The real page is /floor-and-vent-cleaning. Users and crawlers hit a dead end from a primary service card.
- Fix: In Duda editor, re-point that button/image link to /floor-and-vent-cleaning. Optionally add a 301 /house-cleaning -> /floor-and-vent-cleaning in Duda redirects.
- Effort: Low | Surface: Codebase/CMS | Verify: curl -sI https://www.extratouchcleaningspecialist.com/house-cleaning returns 404 now; after fix, no href=/house-cleaning in home HTML.

### 2. [High] Apex domain extratouchcleaningspecialist.com fails TLS handshake (TO VERIFY)
curl through the proxy to https://extratouchcleaningspecialist.com/ ends with 'TLS alert, unrecognized name (624)' - the alert is returned by the remote edge during SNI (the proxy only tunnels CONNECT), which suggests no certificate/vhost for the apex name. Not confirmed from a normal network; plain http:// untestable here. If real, anyone typing or linking the bare domain gets a security error and loses link equity.
- Fix: From a normal browser/network test https://extratouchcleaningspecialist.com and http://extratouchcleaningspecialist.com. If it fails, in Duda > Domain settings add the apex, enable SSL for it, and set 301 apex -> https://www. Also fix DNS (A/ALIAS for apex) at the registrar.
- Effort: Low | Surface: Hosting/DNS | Verify: Run: curl -sIL https://extratouchcleaningspecialist.com/ and expect 301 to https://www.extratouchcleaningspecialist.com/ with valid cert.

### 3. [Low] Only HSTS and nosniff security headers present
home.headers shows no Content-Security-Policy, X-Frame-Options/frame-ancestors, Referrer-Policy or Permissions-Policy. Platform-managed (Duda), so limited control; not a ranking factor.
- Fix: Request via Duda support if available; otherwise accept. Low priority.
- Effort: Medium | Surface: Hosting/DNS | Verify: curl -sI homepage and look for referrer-policy / x-frame-options.

### 4. [Medium] Structured data only on homepage; thin LocalBusiness markup
Only home has JSON-LD (WebSite + HomeAndConstructionBusiness); other 4 pages none. No areaServed, sameAs (Facebook/Yelp/Google Maps links exist), no Service nodes, telephone unformatted '8016749509'. Delegated detail to schema audit.
- Fix: Add LocalBusiness subtype with areaServed (Sandy, Draper, Midvale, Cottonwood Heights...), sameAs, E.164 telephone, and Service JSON-LD on service pages via Duda custom code.
- Effort: Medium | Surface: Codebase/CMS | Verify: Rich Results Test / grep ld+json on each page.

### 5. [Medium] og:image host typo on /floor-and-vent-cleaning
og:image is https://lirp.cdn-website.com/... (extra 'l') vs irp.cdn-website.com on other pages; social previews for that page likely have no image. Seen in pages/floor_and_vent_cleaning.raw.html.
- Fix: Re-set the page's social image in Duda SEO settings so it uses irp.cdn-website.com.
- Effort: Low | Surface: Codebase/CMS | Verify: Open og:image URL for the page; expect 200 image.

### 6. [Low] 404 page returns descriptive homepage-like title/description and og tags
/house-cleaning 404 body serves title 'Extra Touch Cleaning Specialist | Cleaning Services' and a 'Welcome to the homepage' description; status code is correct (404) and canonical /dmPageNotFound.
- Fix: Acceptable (true 404). Optionally customise the Duda 404 with links to services and phone.
- Effort: Low | Surface: Codebase/CMS | Verify: curl -I a random path returns 404.

### 7. [Medium] Images lack width/height; first content image lazy-loaded; links without accessible text
page_checks.py --file on each raw page: images-missing-dimensions (all 5), first-image-lazy-loaded (home), links-without-text (all 5), wide-dom-node (4 pages). 24 gallery images on home have no w/h attributes; the page is ~230KB HTML. CWV not measured (PSI not available).
- Fix: Set width/height on gallery images, eager-load the first above-the-fold content image, give icon/logo/phone/mail links aria-labels. Re-test with PSI from a normal network.
- Effort: Medium | Surface: Codebase/CMS | Verify: Run PSI/Lighthouse mobile on home; check CLS and LCP.

### 8. [Info] Sitemap/robots OK but robots.txt has stray content-signal and no AI-bot policy decision
robots.txt: 'Content-Signal: search=yes, ai-input=yes, ai-train=yes' under User-agent: *, no Disallow. Permits AI training; confirm this is intentional. llms.txt auto-generated lists 5 pages.
- Fix: Decide on ai-train preference with the owner; no SEO impact either way.
- Effort: Low | Surface: Codebase/CMS | Verify: Review robots.txt in Duda.

### 9. [Info] Cache-Control no-cache, must-revalidate on HTML
home.headers; platform default (d-cache: from-cache indicates edge cache). Not a ranking issue.
- Fix: None required.
- Effort: Low | Surface: Hosting/DNS | Verify: n/a

## Notes
- page_checks.py --file run on all 5 raw pages: 45 checks each, 0 Critical/High, 2-4 Medium/Low (see findings).
- Not tested (sandbox): http->https redirect, apex redirect, PSI/CWV, mobile rendering screenshots, security headers via transport_check.py (DNS blocked). www->path redirects: /About-Us case variant returns 404 (no case-insensitive redirect), /index.html 404.
- Redirect chains: none observed on www (homepage 200 direct).
