# Performance / Core Web Vitals (LAB APPROXIMATION - not field data)

Method: PSI API tried once -> HTTP 429 quota exhausted (no retry). No CrUX/field data available. Playwright (Chromium via agent proxy), 3 runs per page, cache disabled.
Mobile: 360x640 DPR3, 4x CPU throttle (CDP), 150ms RTT, 1.6Mbps down. Desktop: 1350x940, no throttle. Raw: raw/lab-cwv.json.
Limits: proxy adds latency; not Lighthouse; Housecall Pro widget, rtc.multiscreensite.com, static-cdn.dwhitelabel.com, GTM, cloudfront and Mapbox were blocked (403 from sandbox proxy), so real-user cost of those scripts is NOT measured and is likely worse than shown.

## Medians (3 runs)
| Page | Profile | LCP | FCP | TTFB | CLS | Long tasks (count / total ms) |
|---|---|---|---|---|---|---|
| / | mobile | 6.45s (5.6-6.6) | 0.48s | 0.24s | 0.019 | 3-5 / 283-497 |
| /carpet-cleaning | mobile | 5.33s | 1.60s | 0.21s | 0.049 | 2-3 / 232-270 |
| /reviews | mobile | 3.89s | 1.53s | 0.22s | 0.005 | 2-4 / 165-284 |
| / | desktop | 0.46s | 0.23s | 0.12s | 0.015 | 0 |
| /carpet-cleaning | desktop | 0.72s | 0.38s | 0.10s | 0.047 | 0-1 / <=56 |
| /reviews | desktop | 0.64s | 0.38s | 0.10s | 0.010 | 0 |

Verdict (lab only): Desktop LCP/CLS pass. Mobile LCP fails the 2.5s good threshold on all 3 pages in this throttled approximation (homepage >4s = "poor" band). CLS passes everywhere. INP cannot be measured in lab (no interactions); long tasks (<=~500ms total, max count 5) suggest moderate main-thread load on 4x CPU.

## LCP element
Same on all pages: a DIV.flex-element.grid with a background image: "Extra+Touch+Cleaning+Specialist+(1)-{543h|640w|1920w|2880w}.png" (Duda-resized PNG). This is the hero image, a PNG (not WebP/AVIF). Response header `link: rel=preload ... Extra+Touch+Cleaning+Specialist+(1)-1920w.png fetchpriority=high` preloads the 1920w variant for every viewport; curl -I shows that file is 6,450,011 bytes (image/png, max-age=31536000). Mobile LCP in the lab used the 543h variant (~140KB) so the 6.4MB preload is a likely wasted/competing download on mobile (needs confirmation in a real-device trace; not observed completing in the throttled run).
Other sizes (curl -I): 264w 36.5KB, 1920w "(...)--282-29" 125KB.

## Weight (mobile run 1, transfer from content-length; partial because blocked hosts failed)
Home ~2.0MB (64 reqs, DOM 944 elements; images 1.70MB, fonts 217KB). /carpet-cleaning ~0.88MB, /reviews ~0.50MB. Desktop home ~2.67MB, carpet-cleaning ~3.5MB.
Largest mobile images: "(3)-2452h.png" 541KB, Housecall S3 logo PNG 180KB (served at 180x98 / 197x198, uncompressed S3 PNG, off-CDN), hero 543h 140KB, gallery jpgs 40-90KB each. Gallery images use loading=lazy (good); gallery is 13 Facebook-origin JPGs via Duda `opt/` resizing (640w/1920w, JPEG; no WebP/AVIF observed).
DOM: 569-1016 elements (under the 1,500 guideline).

## Render-blocking, fonts, third parties, caching
- Stylesheets: Duda CSS (withFlex_0.min.css, home_withFlex_0.min.css, WIDGET_CSS, runtime CSS) plus Google-style fonts CSS (irp.cdn-website.com/fonts/css2: Cormorant Garamond) are render-blocking in head; 27 script tags in server HTML, jQuery 3.7.0 and ~20 Duda module scripts from static.cdn-website.com. Not controllable on Duda beyond reducing widgets.
- Fonts: 4-5 woff2 families (Open Sans, Work Sans, Heebo, Montserrat, Cormorant Garamond), ~180-217KB; font-display:swap x4, block x1 (raw/home.raw.html). Fonts cache 30 days.
- Third parties: Housecall Pro (booking/chat), Duda rtc, whitelabel static, GTM, cloudfront, Mapbox: blocked here, unmeasured. Housecall S3 logo loaded cross-origin.
- Caching: HTML `cache-control: no-cache, must-revalidate` (normal for Duda, TTFB still ~0.1-0.25s in lab, `d-cache: from-cache`); CDN images max-age 604800 (resized) or 31536000, CSS/JS 1 year, fonts 30 days. HTTP/2, brotli, HSTS. Speculation-rules prerender header present.
- CLS: highest on /carpet-cleaning (0.047-0.049), still good.
