# Performance (CWV) - prestigeazcarpentry.com (2026-12-16)

**Score: 55/100 (LAB APPROXIMATION ONLY, not PSI/Lighthouse, no CrUX field data).**
Basis: Playwright lab run (raw/lab-cwv.json), 3 runs/page, medians. Mobile = Moto G4 emulation, 4x CPU, 150ms RTT, 1.6 Mbps, cache disabled, via a sandbox proxy (adds latency). Desktop unthrottled.
Limitations: PSI API returned HTTP 429 (daily quota exhausted, quota_limit_value 0). CrUX not available. GTM, backend/widgets.leadconnectorhq, Cloudflare Insights and Turnstile hosts were blocked (HTTP 403 from proxy), so real-world JS cost is likely HIGHER than measured. Transfer KB in lab JSON (58-102 KB) undercounts because cross-origin resources report 0 transferSize; do not cite it as page weight. TBT~ is the sum of long-task excess over 50ms, not Lighthouse TBT.

## Lab medians
| Page | Profile | LCP ms | FCP ms | TTFB ms | CLS | LCP element |
|---|---|---|---|---|---|---|
| / | mobile | 46,444 | 1,896 | 564 | 0.046 | VIDEO bg (mp4, 4.38 MB) |
| / | desktop | 1,304 | 392 | 220 | 0.037 | same VIDEO |
| /TucsonAZ | mobile | 2,760 | 396 | 203 | 0.002 | hero jpg (DIV bg) |
| /TucsonAZ | desktop | 580 | 216 | 171 | 0.045 | hero |
| /OurProjects | mobile | FAILED (3/3 goto timeouts at 90s) | - | - | - | - |
| /OurProjects | desktop | 784 | - | - | 0.038 | jpg |
| /contact | mobile | 3,512 | - | - | 0.044 | hero jpg |
| /contact | desktop | 524 | - | - | 0.031 | hero jpg |
Home mobile "TBT~" 678-1615 ms (median 784); inner pages 182-308 ms mobile, ~0 desktop. CLS under 0.1 everywhere (home mobile run 1 hit 0.072).
Verdict (lab): Home mobile LCP Poor (>4s); /contact Needs Improvement (3.5s); /TucsonAZ mobile borderline NI (2.76s); desktop Good; CLS Good; INP not measurable in lab.

## Corpus analysis
- Home server HTML: 758,436 bytes raw, 85,810 bytes over the wire (brotli). TTFB 0.23s via curl (x-ghl-cache HIT; cf-cache-status DYNAMIC; cache-control max-age=60). Good. Inner pages 400-570 KB raw.
- Inline weight on home: ~269 KB inline JS (incl. window.__NUXT__ config ~258 KB blob, 85 KB JSON-LD, 75 KB custom script) and ~291 KB inline CSS; 98 @font-face rules. 13 script tags (7 external), 11 stylesheet links.
- External JS/CSS from stcdn.leadconnectorhq.com: libphonenumber-js, intl-tel-input (JS+CSS+utils), _preview/B3QTh5xN.js, _preview/style.7bnxL38-.css (GHL forms CSS loaded on all pages, incl. pages needing no form).
- Fonts: at least 8 separate Google Fonts CSS requests (css? families Archivo/Inter/Roboto/Poppins, weights 100-900 with italics, plus 5 css2 Inter/Archivo links). Heavy duplicated font requests; render-blocking stylesheet links with display=swap (good, avoids FOIT). Preload as=style for fonts present.
- Render-blocking: the stylesheet links above (Google Fonts x several, GHL forms CSS, intl-tel-input CSS) are in head without media trick except one Roboto link.
- Hero video: autoplay muted bg mp4, 4,377,310 bytes (Content-Range), poster="" empty, served cache-control public max-age=31536000, cf HIT. It is the home LCP element; at 1.6 Mbps it takes ~22s+ to fetch fully, matching the 46s LCP. A second template video has poster="your-thumbnail-image.jpg" (placeholder, 404 likely; TO CONFIRM).
- Images: all 20 home imgs and every inner page's imgs lack width/height attributes (crawl: noW/H = all). Home: 4 lazy, 16 not lazy. Many full-size originals from assets.cdn.filesafe.space (e.g. 2048x1536 jpg, one 663,551 bytes; PNGs 800x600), while only a few use images.leadconnectorhq.com resized f_webp (that one variant is 93,020 bytes vs 663,551 original, ~86% smaller). Cache-control on images: max-age=31536000 (good).
- Console errors: 13 on home, 7 on most pages, 12 on /contact (largely blocked-host related in our render; not counted as site defects).
- Page HTML is the same ~480-570 KB template bloat on every page.

## Findings (prioritised)
1. High: Home hero background video 4.4 MB, no poster, is LCP element; mobile LCP 46s in lab (throttled). Fix: add poster image, preload poster, serve smaller mp4 (<1 MB) or skip video on mobile, set preload none/metadata.
2. High: Home inline payload (~270 KB JS, ~290 KB CSS, 758 KB HTML) drives mobile long tasks (TBT~ 784 ms median). Platform-limited; trim sections, remove unused custom scripts.
3. Medium: Fonts: 8+ Google Fonts requests with 9 weights x italics. Restrict to the 2 families/4 weights in use, merge into one request.
4. Medium: Inner-page mobile LCP 2.8-3.5s from hero JPG; use the images.leadconnectorhq.com resized webp variants and preload hero.
5. Medium: No width/height on any images (CLS risk; measured CLS currently <0.1).
6. Low: /OurProjects mobile run timed out 3/3 at 90s (23 images, 3 lazy); retest, may be proxy artifact. TO CONFIRM.
7. Low: GHL forms CSS and intl-tel-input loaded on all pages; HTML cache max-age=60.
Platform caveat: GoHighLevel controls much of the head/JS; fixes are limited to page content, media and custom code.
