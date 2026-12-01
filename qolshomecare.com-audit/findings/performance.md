# Performance (CWV) findings: qolshomecare.com (2026-12-01)

## Data availability
- PageSpeed Insights: NOT obtained. Calls to www.googleapis.com/pagespeedonline/v5/runPagespeedInsights (mobile and desktop; also pagespeedonline.googleapis.com) returned HTTP 404 through the sandbox proxy. No psi-*.json saved (error pages only). Bundled pagespeed_check.py fails (no DNS).
- CrUX/field data (INP, LCP, CLS p75): NOT available. No field-data pass/fail can be stated. Lab LCP/CLS/TBT: not measured. Re-run PSI or CrUX Vis from a networked machine.
- What was measured: curl from the sandbox (single request, not field data), crawl corpus (raw/crawl-summary.json), asset headers.
- Performance score: null (no Lighthouse run; no score invented).

## Observed
- Homepage TTFB via curl: 0.16s (one sample from sandbox via Cloudflare; below 0.8s guidance). HTML 28.7 KB raw (gzip). Other pages 11.7-21.2 KB. Rendered load (Playwright via proxy, not Lighthouse) 1.2-2.6s; console errors: none on all 29 pages.
- Stack: static HTML, 1 external CSS (/styles.css, 38,485 B, 8,893 B gzipped), no first-party JS (only Cloudflare injected challenge script), Google Fonts CSS (DM Sans, Playfair Display, display=swap, preconnect present).
- No preload / fetchpriority hints in homepage HTML.

## Findings
1. HIGH, Cache-Control `public, max-age=0, must-revalidate` on HTML AND every static asset checked (styles.css, favicon.png, both headshots, 7 webp images). Returning visitors revalidate everything; repeat-view cost and Lighthouse "efficient cache lifetimes" flag. Fix: long max-age + immutable for assets (fingerprint styles.css filename), keep HTML revalidating. Effort Low. Surface Hosting/DNS (host headers file or Cloudflare cache rules). Verify: `curl -sI https://qolshomecare.com/styles.css | grep -i cache-control`.
2. HIGH, Team headshots are PNG: kim-lewis-headshot.png 293,586 B and colleen-sbarboro-lewis-headshot.png 274,229 B (1536x1536 natural, width/height attrs 1536), loaded on the homepage (lazy). 568 KB combined; convert to WebP/AVIF and serve at rendered size via srcset (rendered CSS size not measured). Also likely on /about/meet-the-team/ (4 imgs). Effort Low. Codebase. Verify: file sizes under ~60 KB each.
3. MEDIUM, Service illustrations are WebP at 1024x1024, 36-82 KB each (companionship 80,068; personal-care 56,342; around-the-clock 36,036; urgent-care 82,168; dementia-care 78,394; post-hospital 50,544; support-at-home 77,422). Homepage image total about 1.2 MB if all loaded (headshots+illustrations; companionship used twice). Right-size with srcset if displayed well under 1024px (rendered size unmeasured). Effort Low.
4. MEDIUM, Google Fonts loaded as a render-blocking stylesheet from fonts.googleapis.com (2 families, 7 weights total: DM Sans 400/500/600/700, Playfair 500/600/700). display=swap mitigates FOIT but adds third-party round trips and can cause font-swap CLS. Fix: self-host WOFF2 subset, preload the 1-2 critical weights, trim weights. Effort Medium. Codebase. Verify: no requests to fonts.googleapis.com/gstatic.
5. LOW, styles.css (38 KB) is render-blocking; with single CSS file and HTTP/2 this is acceptable. Optional: inline critical CSS. Effort Medium.
6. LOW, favicon.png is 96x82 natural but 54x54 attrs and 8,650 B; used as a logo `img` without lazy (fine, above fold). Could be SVG/WebP. Effort Low.
7. LOW, Images have explicit width/height attributes on all inspected imgs (good for CLS); verify CSS keeps aspect ratio. One homepage img (support-at-home.webp) reports natural size 0x0 in the crawl (lazy, not loaded at capture; not an error).
8. INFO, Cloudflare injected inline script (challenge-platform/jsd) at end of body; small, async via iframe. Sets __cf_bm cookie.
9. INFO, LCP element on homepage not measured. No hero image present in the first 12 imgs (logo, then lazy images), so LCP is probably text; confirm in PSI.

## What works
- No first-party JavaScript, so INP risk appears low (unmeasured).
- Small HTML (<30 KB), gzip enabled, HTTP/2, Cloudflare CDN, TTFB sample 0.16s.
- Below-fold images use loading=lazy and have explicit dimensions; WebP used for illustrations.
- Preconnect to font hosts, font-display swap.
- No console errors across 29 pages.
