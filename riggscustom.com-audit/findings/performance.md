# Performance (LAB approximation, not field data)

Score: **38/100** (analyst judgement, not a Lighthouse score). No CrUX data: PSI API returned 429 on the single attempt.

Method: Playwright Chromium through the sandbox proxy, 3 runs per page/profile, cache disabled. Mobile 360x640 DPR3, 4x CPU, 150 ms RTT, 1.6 Mbps; desktop unthrottled. Mobile runs ran 4 in parallel on 4 cores. Chromium ran without the OS sandbox (Playwright default). Chat and review widget hosts were blocked. Data: `raw/lab-cwv.json`.

## Status (lab medians)
| Page | Mobile LCP | FCP | TTFB | CLS | Long tasks (total) | Image MB | Requests | Desktop LCP |
|---|---|---|---|---|---|---|---|---|
| / | 5.9 s Poor | 2.08 s | 0.23 s | 0 | 350 ms | 27.1 | 34 | 0.70 s |
| /services/kitchen-remodeling | 8.9 s Poor | 2.12 s | 0.43 s | 0 | 263 ms | 11.7 | 18 | 0.70 s |
| /locations/mesa | 9.8 s Poor | 1.85 s | 0.28 s | 0 | 273 ms | 14.7 | 19 | 0.82 s |
| /gallery | 106.2 s Poor | 1.71 s | 0.30 s | 0 | 117 ms | 29.2 | 30 | 1.12 s |

LCP: fail (mobile, lab). CLS: pass (lab, desktop max 0.0038). INP: not measured.

## Experiment: other content images aborted (mobile, 3 runs, medians)
/ 2.8 s; kitchen 3.1 s; mesa 3.3 s; gallery 19.5 s (its hero alone is 3.49 MB). Lazy loading alone is therefore not enough to reach 2.5 s; hero compression and earlier discovery are also needed.

## Findings, in priority order

### 1. [Critical] Full-size camera originals served to every device
LAB: image transfer per page is 27.1 MB (/), 11.7 MB (/services/kitchen-remodeling), 14.7 MB (/locations/mesa), 29.2 MB (/gallery), identical on mobile and desktop. Many files are 4032x3024 JPEGs of 2.9-3.5 MB. Mobile network-idle took 144 s, 63 s, 79 s, 155 s.

- Fix: Resize to display size and serve WebP with responsive srcset (e.g. 480/828/1600 w). Target under about 200 KB per content image and under 2 MB per page (targets, not measured). The GoHighLevel image proxy images.leadconnectorhq.com/image/f_webp/q_80/r_<width>/u_<url> returned 200 image/webp for bc556f42: 3,493,422 B original, 371,262 B at r_1600, 112,388 B at r_828.
- Effort: Medium; surface: Codebase/CMS
- Verify: Image bytes per page under 2 MB in DevTools mobile; no content image over 300 KB

### 2. [Critical] Mobile LCP is Poor on all four tested pages (lab)
LAB median of 3, mobile throttled: / 5.9 s, /services/kitchen-remodeling 8.9 s, /locations/mesa 9.8 s, /gallery 106.2 s. LCP element is a CSS background-image DIV hero in each case. The hero competes with every other image for bandwidth. Aborting all other content images (3 runs each) gave 2.8 s, 3.1 s, 3.3 s, 19.5 s. Desktop unthrottled LCP 0.70-1.12 s.

- Fix: Lazy-load every below-the-fold image (loading=lazy; CSS backgrounds via IntersectionObserver), render the hero as a real <img fetchpriority=high> (or preload it), and compress it. Compress the gallery hero (bc556f42, 3.49 MB) first.
- Effort: Medium; surface: Codebase/CMS
- Verify: Mobile LCP at or under 2.5 s in PSI lab and CrUX p75 once data exists

### 3. [High] Browsers receive an empty client-rendered shell; prerendered HTML goes to other clients
Requests with 'Sec-Fetch-Dest: document' (real browsers) get a 2,937-character shell for /about with no <h1> and about 206 characters of text, then must download /assets/index-C_u-luQ2.js (163 KB transferred) before content and hero are discovered. Requests without that header (curl, a Googlebot UA string) get a 20,585-byte prerendered document. So the saved raw corpus is not what visitors receive. LAB mobile: TTFB 0.23-0.43 s, FCP 1.7-2.1 s, hero request starts at 1.6-1.7 s. Real Googlebot behaviour was not observed.

- Fix: Serve the prerendered/SSR HTML to all visitors if the platform allows (ask GoHighLevel support); otherwise add a hero preload to the shell. Keep bot and user content equivalent.
- Effort: High; surface: Codebase/CMS
- Verify: curl -H 'Sec-Fetch-Dest: document' returns an H1 and body text

### 4. [High] No lazy loading and no width/height on images
Rendered DOM: 0 of 27/13/12/24 <img> elements have loading=lazy and 0 have both width and height (/, kitchen, mesa, gallery). Lab CLS was still 0-0.004, so the missing dimensions are a latent risk, not an observed CLS failure.

- Fix: Add loading=lazy to below-the-fold images and intrinsic width/height to all.
- Effort: Low; surface: Codebase/CMS
- Verify: All <img> have width and height; off-screen images are lazy

### 5. [Medium] Oversized icons, logo, favicon and chat avatar
Instagram icon 2000x2000 PNG 1.24 MB; favicon 4167x4167 PNG 952 KB; logo 4167x4167 PNG 571 KB; Google badge 2000x2000 PNG 283 KB; a 2.0 MB chat avatar PNG (assets.cdn.filesafe.space, referenced in prerendered HTML; widget blocked in lab).

- Fix: Use SVG or PNG/WebP at about 2x display size (each a few KB to tens of KB); favicon 48-180 px; avatar 96 px.
- Effort: Low; surface: Codebase/CMS
- Verify: Each icon/logo under 30 KB

### 6. [Info] Third-party widgets not measured
widgets.leadconnectorhq.com (chat/form, on tested pages) and links.riggscustom.com (review widget, /) were blocked by the sandbox proxy. Their main-thread, LCP, CLS and INP cost is excluded.

- Fix: Re-run PSI/DevTools from an unrestricted network; load chat on interaction or after load if it is costly.
- Effort: Low; surface: Codebase/CMS
- Verify: PSI run with widgets loading

### 7. [Info] No field data; INP not assessed
PSI API returned 429 (daily quota) on the single attempt; CrUX was not obtained. INP needs real interactions. Lab long tasks on mobile totalled a median 117-350 ms, a proxy only.

- Fix: Check Search Console Core Web Vitals and PSI field data with an API key.
- Effort: Low; surface: Off-Site Accounts
- Verify: PSI/CrUX shows p75 LCP, INP, CLS or reports insufficient data

### 8. [Info] HTML compression is gzip only
With Accept-Encoding br,gzip the server returned gzip for HTML, JS and CSS. Transfer sizes are small, so gain is minor.

- Fix: Enable Brotli if the host exposes it.
- Effort: Low; surface: Hosting/DNS
- Verify: content-encoding: br

## Expected impact (estimates, not measured)
Resizing plus lazy loading should cut page weight by more than 80% and bring mobile LCP on /, kitchen and mesa near 3 s or lower; reaching 2.5 s likely also needs the hero preloaded or present in the initial HTML.

## Largest images (vibe.filesafe.space/1780881396095245587/attachments/, bytes)
| File | Bytes | Pixels |
|---|---|---|
| 5ed0ad4f...jpg | 3,515,540 | 4032x3024 |
| bc556f42...jpg (gallery hero) | 3,493,422 | 4032x3024 |
| 7831e9d1...jpg | 3,419,447 | 4032x3024 |
| 1a632c5e...jpg | 3,272,220 | not checked |
| a27f5274...jpg | 3,258,198 | not checked |
| 5feb52a2...jpg | 3,157,119 | not checked |

## Caching
/assets/*: max-age=31536000, immutable. Images: max-age=31536000, cf-cache-status HIT. /__vibe/analytics.js: max-age=3600. Browser HTML: no-cache, must-revalidate, max-age=0.
