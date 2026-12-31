# Performance: fourwallselectric.com (2026-12-31)

**Score: 55/100** (analyst judgement from lab data; not a Lighthouse score).

**All numbers are LAB. No field data exists for this audit** (PSI returned 429; no CrUX key). Pass/fail at Google's 75th percentile cannot be determined. INP was not measured and cannot be measured by a load-only lab run.

Method: Playwright Chromium, 3 runs per page, medians. Mobile: 360x640, DPR 3, 4x CPU, 150 ms latency, 1.6 Mbps, cache off. Desktop: 1350x940, unthrottled, cache off. Raw: `raw/lab-cwv.json`.

## Lab results

| Page | Mobile LCP | Mobile CLS | Mobile TTFB | Images at load / after scroll (mobile) | Desktop LCP | Desktop CLS | Desktop images at load |
|---|---|---|---|---|---|---|---|
| / | 2.99 s (needs improvement) | 0.024 | 212 ms | 7.3 / 16.0 MB | 1.21 s | 0.008 | 16.0 MB |
| /electrical-panel-upgrades/ | 2.50 s (at the limit) | 0.002 | 208 ms | 2.0 / 3.1 MB | 1.33 s | 0.004 | 2.0 MB |
| /electrician-glendale-az/ | 2.58 s (needs improvement) | 0.002 | 222 ms | 2.9 / 11.1 MB | 1.22 s | 0.006 | 10.6 MB |
| /our-work/ | **15.25 s (poor)** | 0.010 | 309 ms | 2.5 / 4.9 MB | 0.93 s | 0.008 | 6.5 MB |

CLS is good everywhere. TBT is at most 16 ms (mobile), so there is little main-thread blocking from first-party code. Third-party scripts were blocked, so their cost is unknown.

## LCP element and cause
- Mobile `/`: hero paragraph (`P`, "Residential electrical repairs..."). Service and city page: the `H1`. LCP equals FCP, so nothing paints until JavaScript has rendered.
- Desktop `/`: `H1`. Desktop service and city pages: hero image (`fetchpriority=high`), with 720-850 ms resource load delay because the image is only discovered after JS runs.
- `/our-work/`: hero image `.../6a8f88321a899e426447e380.png` (833 KB, `loading=eager`, no fetchpriority). Mobile subparts: TTFB 0.2-0.3 s, load delay 1.4-1.6 s, **download 13.3 s**, render delay 0.02 s. It shares the connection with 6 eager gallery JPEGs and a 595 KB icon.

## Findings (by impact)

### 1. Critical: photos and icons are shipped as unoptimised originals
- No observed `img` has `srcset` or `<picture>`; large photos are PNG.
- `37ddde95-....png`: **593 KB, 1200x1200, displayed at 24-28 px**. It loaded on every tested page.
- `6a8bed91....png` 2.1 MB; `6d372bdc-....png` 1.49 MB; `67e9b713-....png` 1.49 MB; `846039cf-....png` 1.25 MB; `c1598f0c-....png` (actually JPEG) 1.11 MB.
- Recompression test (WebP q78, resized): 593 KB to 2 KB; 2.1 MB to 62 KB; 1.25 MB to 59 KB; our-work hero 833 KB to 28 KB. The platform CDN resizer works today: `https://images.leadconnectorhq.com/image/f_webp/q_80/r_768/u_<original URL>` returned 68 KB and 64 KB for the 2.1 MB and 1.25 MB files.
- Fix: re-upload resized WebP (icon about 96 px, cards about 800-1080 px), or use resizer URLs with `srcset`/`sizes`. Check quality by eye. Expected: most image bytes removed (about 90% or more on the sampled files); `/our-work/` mobile LCP should fall by many seconds (estimate, re-measure).

### 2. High: `/our-work/` eager-loads the gallery against the hero
Six gallery images are `loading=eager`. Set them to `lazy` except any visible in the first viewport, add `fetchpriority="high"` to the hero, and compress per finding 1.

### 3. High: browsers get an empty client-rendered shell
- Browser navigations receive a shell of about 2.2 KB gzipped; curl/Googlebot receive prerendered HTML (audit context; `raw/shell.html`).
- Mobile waterfall, one run of `/`: main JS done 1.07 s, then about 17 route and icon chunks 1.18-1.95 s, H1 visible 2.73 s, FCP 3.0 s. There is no `modulepreload`.
- The one render-blocking resource is `/assets/index-hHdlTmAE.css` (18 KB transferred, done at 0.6-1.0 s). It is small and not the main problem.
- Fix: serve the prerendered HTML to browsers too. If the builder does not allow that: fewer chunks or `modulepreload`, and a preload for each hero image. These are platform controls and may need a GoHighLevel support request.

### 4. Medium: lazy loading does not limit initial downloads enough
On `/`, 7.3 MB (mobile) and 16.0 MB (desktop) of images were fetched before any scrolling, although most are `loading=lazy`. Likely cause (not verified): Chrome's generous lazy-load distance and images sitting within it while the client render lays out. Compression is the reliable fix; then re-measure.

### 5. Low: third-party weight not measured
The pages request gtag (GA4 and Ads), a lead form from `link.leadmastermedia.com` and a Google Maps embed on `/`; all were blocked here. Real mobile results may be worse, especially INP. Load the form and map on interaction or near viewport.

### 6. Low: no `width`/`height` on images; DOM above 1,500 elements
CLS is currently fine because CSS reserves the space; keep it that way when changing images. DOM: 1,919 (`/`), 1,871 (panel), 1,756 (Glendale).

## What works
- TTFB about 0.12-0.3 s in lab, Cloudflare cache HIT on HTML.
- JS/CSS: gzip, `max-age=31536000, immutable`. Images: `max-age=31536000`, cache HIT.
- Small first-party code: JS about 150 KB, CSS about 22 KB transferred.
- Low CLS; desktop LCP good on all four pages; font stylesheet loaded non-blocking.

## Limits
- Proxy forced HTTP/1.1 (real users get HTTP/2), which changes request contention.
- The 150 ms added latency does not visibly show in the measured TTFB, so mobile may be optimistic.
- Chromium ran without its sandbox (Playwright default when run as root on this system).
- Only 4 of 30 sitemap pages were tested.

## Verify after fixes
Re-run PSI with an API key on the same four URLs and check Search Console Core Web Vitals for field data (may stay empty at low traffic).
