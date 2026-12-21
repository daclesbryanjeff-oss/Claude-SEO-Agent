# Images findings (score 72/100)

## What works
- Every <img> in the corpus has an alt attribute (home 26/26, other pages 3/3). No missing alts.
- Duda CDN delivers responsive variants: in a live mobile render the 1920w originals were replaced with 600w-1600w (e.g. Deep+Carpet+Cleaning-640w.png 28KB, 1600w 116KB) and content negotiation returned image/jxl; total image transfer after a full scroll was 5.4MB on mobile (62 image responses) and 3.6MB on desktop (64 responses). Large originals (4-6MB PNG) are not what a modern browser downloads.
- Below-fold gallery and service images use lazy loading (loading=lazy plus JS data-src), so only 4 images load above the fold. The hero image is preloaded with fetchpriority=high (Link header) and was 427KB (jxl) at 1920w.
- Gallery JPEGs are modest: 55-362KB at 1920w; 640w variants 36-131KB.
- Header logo uses a 264w variant (18-37KB) with explicit width=568/height=382.

## Findings
### [Medium] 13 gallery/CTA links have the anchor text 'Button' and all point to the homepage
crawl-summary.json homepage links: 13 links with text 'Button' and href https://www.extratouchcleaningspecialist.com/ . They provide no information to users of screen readers or to crawlers (generic anchor text) and are duplicate links to /. These are the Duda flex buttons around the 'See our work' gallery/section.

Fix: In the Duda editor give each button real text/aria-label (e.g. 'Book carpet cleaning in Sandy') and point to the proper target (/carpet-cleaning, booking link) or delete the empty button widgets. If gallery tiles are meant to open a lightbox, ensure they are keyboard accessible with an accessible name. (effort Low; Codebase/CMS)

### [Medium] Alt text is machine-generated, generic and partly repetitive; no service or location context
Gallery alts read like auto-captions: 'A person is cleaning a rug with a machine.', 'A vacuum cleaner is cleaning a dirty carpet in a room.' (used twice, for two different photos), 'A staircase leading up to a pipe in a dark room.', 'A blue dryer is sitting on a carpet in a room.' (the file is Flood+Restoration, so the real subject is likely an air mover used in water damage restoration: TO CONFIRM). Before/after photos are described as 'A before and after picture of a dirty carpet' without saying what was cleaned. Logo alt 'A blue logo for extra touch cleaning specialist' is correct but wordy. Each alt is duplicated in aria-label (harmless, redundant). Two-thirds of the images are stock (pexels-photo-*) and the rest are Facebook photo downloads (numbered _n.jpg/_o.jpg filenames, probably real job photos: TO CONFIRM).

Fix: Rewrite alts to be specific and honest, e.g. 'Hot water extraction deep cleaning a living room carpet, Sandy UT' for real job photos; unique per image; mark decorative stock/background images alt="". Do not keyword stuff. Rename uploads (e.g. carpet-stain-removal-sandy-ut.jpg) when re-uploading. (effort Medium; Codebase/CMS)

### [Medium] Gallery images have no src in the server HTML and no width/height (JS-lazy data-src)
home.raw.html: the 22 gallery/service <img> tags carry data-src only (src empty), loading=lazy, no width/height and no srcset (0 of 26 imgs have srcset; Duda swaps variants through JS). Rendered DOM shows them as 0x0 until scrolled. Consequences: (a) crawlers/AI fetchers that do not run JS see no image URLs for the gallery; (b) no intrinsic size attributes, so layout shift risk when each loads (CLS not measured here, no lab data); (c) native responsive srcset and sizes are not used.

Fix: Duda limits control here; confirm CLS in PageSpeed/CrUX before acting. Where the editor allows, use fixed-height gallery tiles/aspect ratio containers; consider fewer images (see next finding) and mark the first visible one eager. (effort Medium; Codebase/CMS)

### [Medium] Original PNG uploads are very large (3.7-6.5MB); the hero preload points at the 1920w variant
curl -I on irp.cdn-website.com (no Accept negotiation): service photos Stain+Removal-1920w.png 5,649,831 B; Carpet+Protection 5,382,995 B; Deep+Carpet+Cleaning 4,430,665 B; Odor+Elimination 4,316,912 B; Flood+Restoration 3,655,377 B (about 23.4MB combined); preloaded hero 'Extra Touch Cleaning Specialist (1)-1920w.png' 6,450,011 B and a second '(3)' 6,155,531 B; 'Extra Touch Cleaning Specialist-1920w.png' 5,055,252 B. In a Chromium render the CDN served JPEG XL (hero 426,803 B, '(3)' 540,965 B), so real-world impact depends on browser support; browsers without jxl or AVIF/WebP negotiation may fall back to the PNG bytes. Mobile ATF cost in the render: 4 images, ~1.17MB (427K + 541K + 18K + 180K).

Fix: Re-upload photos as optimized JPEG/WebP at max ~1920px wide (target <250KB hero, <150KB others); avoid PNG for photos. Verify the hero on Safari/Firefox via DevTools network panel. (effort Medium; Codebase/CMS)

### [Low] Logo served from a third-party S3 bucket as a 750x750 PNG and reused three times, first instance lazy-loaded
housecall-attachments-production.s3.us-west-1.amazonaws.com/.../image_1587088350.png (750x750, 180,442 B transferred) is the schema logo and the header/footer/mobile logo. Displayed at 136-321 CSS px. On the homepage the first instance carries loading=lazy and zero size attributes, with fractional width="196.953125" on the footer copy. Logo is also a separate Duda copy (264w, 18KB). On inner pages sizes are absent on the header logo.

Fix: Use the Duda-hosted logo (already optimized) everywhere including JSON-LD, so it does not depend on a third-party bucket; set explicit integer width/height; do not lazy-load the above-the-fold logo. (effort Low; Codebase/CMS)

### [Low] Inner pages carry only 3 images (all logo); service imagery is CSS background so it has no alt text
/carpet-cleaning, /floor-and-vent-cleaning, /reviews, /about-us contain just the logo twice plus a logo variant; the visible photo (e.g. the floor polisher on /carpet-cleaning) is a CSS background, giving no image-search signal. No real before/after or team/vehicle photos on service pages.

Fix: Add real job photos as <img> with descriptive alt on service pages; keep decorative hero backgrounds as CSS. (effort Medium; Codebase/CMS)

### [Info] Gallery lacks captions and context
The 'See our work' gallery uses caption-title items on some tiles (e.g. 'Tile & Grout Cleaning' via aria-labelledby on one image) but most tiles have no visible caption. Before/after photos are the strongest trust assets on the site and are not labelled with service or location.

Fix: Add short captions (service, neighborhood) to before/after photos; TO CONFIRM customer permission/job details. (effort Low; Codebase/CMS)

## Notes
- Measured with system Playwright (Chromium) through the proxy plus curl -I on irp.cdn-website.com. Format served depends on Accept header; curl without Accept returns PNG/JPEG originals.
- CLS, LCP and real-user image timings were NOT measured (no PSI/CrUX data); score is a judgement from the evidence above.
- Duda CDN 403s on two URLs in a curl loop were from truncated URLs in my regex, not site errors.
