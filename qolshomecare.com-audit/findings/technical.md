# Technical SEO: qolshomecare.com

Score: 76/100

## What works
- All 29 sitemap URLs return 200, crawl complete, 0 errors (raw/crawl-summary.json meta).
- robots.txt allows all and declares https://qolshomecare.com/sitemap.xml, which resolves 200 application/xml with 29 URLs on the apex host.
- Every page has a self-referencing apex canonical, no meta robots/noindex, lang=en, viewport width=device-width, initial-scale=1, charset utf-8.
- Server-rendered: raw vs rendered HTML are near identical (e.g. home 28,626 vs rendered 28,711 bytes; same 105 anchors, 1 H1 in raw). No JS rendering gap.
- Trailing-slash normalization: /faq 308 -> /faq/; sitemap and canonicals use trailing-slash form consistently.
- Unknown URLs return a true 404 status (not soft-404). HTTP/2, gzip on HTML, TTFB ~0.22s on home via Cloudflare.
- 45 page_checks per page: 0 Critical/High across 29 pages; no mixed content, no missing image dimensions, no missing alt attributes, no heading level skips on home.
- No redirect chains observed; max click depth 2 from home (23 pages at depth 1, 5 at depth 2).

## Findings

### [Medium] No security response headers (HSTS, CSP, X-Content-Type-Options, Referrer-Policy, Permissions-Policy)
- Evidence: curl -sSI on /, /faq/, /sitemap.xml, www home and raw/home.headers show only date, content-type, cache-control, set-cookie, content-encoding, server: cloudflare, cf-ray. None of Strict-Transport-Security, Content-Security-Policy, X-Content-Type-Options, Referrer-Policy, Permissions-Policy, X-Frame-Options are sent. Plain-http redirect could not be tested (proxy HTTPS-only).
- Recommendation: Add headers at the host/Cloudflare (Transform Rules or platform headers config): Strict-Transport-Security: max-age=31536000; includeSubDomains (start without preload); X-Content-Type-Options: nosniff; Referrer-Policy: strict-origin-when-cross-origin; Permissions-Policy: camera=(), microphone=(), geolocation=(); a CSP in report-only first (frame-ancestors 'self' for clickjacking). Enable Cloudflare 'Always Use HTTPS'.
- Effort: Low | Surface: Hosting/DNS
- Verify: curl -sSI https://qolshomecare.com/ shows all five headers; securityheaders.com grade B or better.

### [Medium] www host serves duplicate 200 content instead of 301 to apex
- Evidence: https://www.qolshomecare.com/ and https://www.qolshomecare.com/faq/ return HTTP/2 200 (no redirect). www home canonical is https://qolshomecare.com/ (mitigates, but two crawlable hosts remain). /index.html also returns 200 with apex canonical.
- Recommendation: Add a host-level 301 www -> apex (Cloudflare Redirect Rule: hostname eq www.qolshomecare.com -> concat https://qolshomecare.com, uri.path, preserve query, 301). Optionally 301 /index.html -> /.
- Effort: Low | Surface: Hosting/DNS
- Verify: curl -sSI https://www.qolshomecare.com/faq/ returns 301 with location https://qolshomecare.com/faq/.

### [Medium] First in-content image lazy-loaded on 14 pages (LCP risk)
- Evidence: page_checks first-image-lazy-loaded flagged on 14 of 29 pages (see raw page_checks output per page); crawl imgs show loading=lazy on the first content image (e.g. /services/companionship/ companionship.webp 1024x1024 lazy). Hero/LCP images lazy-loaded delay paint. No fetchpriority/preload on home. Field CWV not measured (no CrUX access).
- Recommendation: Remove loading=lazy (use loading=eager, fetchpriority=high) on the above-the-fold image of each template; keep lazy for below-the-fold images. Consider srcset since 1024x1024 webp is served at all widths.
- Effort: Low | Surface: Codebase/CMS
- Verify: Re-run page_checks --file on saved HTML: no first-image-lazy-loaded finding; PSI LCP element not lazy.

### [Medium] Static assets and HTML served with max-age=0, must-revalidate (no long-term caching)
- Evidence: cache-control: public, max-age=0, must-revalidate on HTML, sitemap.xml, robots.txt, /care-at-home.webp (142,218 bytes) and /favicon.png. ETags are present so revalidation returns 304, but every repeat view costs a round trip per asset.
- Recommendation: Set Cache-Control: public, max-age=31536000, immutable on fingerprinted assets (or at least max-age=86400 / stale-while-revalidate for images and /styles.css); keep HTML revalidating. Cloudflare Browser Cache TTL rule can do this.
- Effort: Low | Surface: Hosting/DNS
- Verify: curl -sI https://qolshomecare.com/care-at-home.webp shows max-age>=86400.

### [Low] 404 page is bare plain text with no navigation
- Evidence: https://qolshomecare.com/nonexistent-xyz returns correct HTTP 404 but content-type text/plain and body 'Page not found' (no HTML, links, or branding). Dead-end for users and no recovery path.
- Recommendation: Serve a branded HTML 404 (keep 404 status) with nav, link to /get-care-now/, /services/ and /faq/, and noindex is unnecessary because status is 404.
- Effort: Low | Surface: Codebase/CMS
- Verify: curl -sI on a bad URL returns 404 with content-type text/html and body contains site navigation.

### [Low] Sitemap has no lastmod; no sitemap-index split by type
- Evidence: sitemap.xml (2,156 bytes, 29 <url> entries) contains only <loc>; no <lastmod>. Fine at this size, but lastmod helps recrawl prioritization.
- Recommendation: Emit accurate lastmod (real content-change dates only) in the build step.
- Effort: Low | Surface: Codebase/CMS
- Verify: sitemap.xml entries contain lastmod matching page changes.

### [Info] IndexNow not implemented; /llms.txt returns 404
- Evidence: No IndexNow key reference found in any saved HTML; /llms.txt returns 404. IndexNow only benefits Bing/Yandex/Naver (not Google); llms.txt is optional with no confirmed ranking effect.
- Recommendation: Optional: add IndexNow key file + submit on publish via scripts/indexnow_submit.py; optional llms.txt.
- Effort: Low | Surface: Codebase/CMS
- Verify: GET /<key>.txt returns key; Bing Webmaster shows IndexNow submissions.

### [Info] Cloudflare __cf_bm cookie set on every response including robots.txt and sitemap.xml
- Evidence: set-cookie: __cf_bm ... Partitioned; Secure on all responses. Harmless to crawlers but adds header weight and can interfere with cacheability on some CDNs.
- Recommendation: Disable Bot Fight Mode cookie for static paths or accept as-is.
- Effort: Low | Surface: Hosting/DNS
- Verify: Responses to /robots.txt contain no set-cookie.

### [Low] HTML delivered with gzip only (no Brotli observed)
- Evidence: Requested Accept-Encoding: gzip, br; HTML responses returned content-encoding: gzip. May be proxy-influenced, so unconfirmed. Home HTML is only ~28 KB, so impact is small.
- Recommendation: Enable Brotli in Cloudflare Speed settings if not already.
- Effort: Low | Surface: Hosting/DNS
- Verify: curl -sI -H 'Accept-Encoding: br' returns content-encoding: br.

## Notes
- TLS/redirect checks via transport_check.py not run (no local DNS); HTTP->HTTPS redirect, cert and TLS version untested. HTTPS/h2 observed through proxy.
- Core Web Vitals not measured; only source-level signals. No CrUX data.
- page_checks run in --file mode per page (no headers JSON), so header-based checks were done via curl.
- Cross-reference: structured data, content, images belong to other specialist reports; hreflang n/a (single language, 0 hreflang).
- No Playwright sandbox warning applicable; render_page not used.
