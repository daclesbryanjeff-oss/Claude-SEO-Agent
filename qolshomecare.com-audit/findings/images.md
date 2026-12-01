# Images (score 78/100)

## What works
- No <img> is missing an alt attribute: 81 imgs across 29 pages; 25 content images have descriptive alt text and the 56 'missing' ones are alt="" on /favicon.png (header + footer logo), which is correct decorative markup because the adjacent link text already reads 'Quality of Life Specialists Home Care'.
- All content images are WebP (21) except two owner headshots; every <img> has explicit width/height (no layout shift; measured CLS ~0).
- Below-the-fold content images use loading="lazy" (25 of 25), and the above-fold logo image does not.
- Image filenames are descriptive (companionship.webp, dementia-care.webp, post-hospital.webp).

## Findings

### [Medium] Owner headshots are 1536x1536 PNGs (~275-294KB each) displayed at ~171px
kim-lewis-headshot.png = 293,586 bytes and colleen-sbarboro-lewis-headshot.png = 274,229 bytes (HEAD via curl), natural 1536x1536, rendered 171x171 on mobile. Combined ~560KB for two small images; loaded lazily on home and other pages (4 occurrences in crawl).
- Recommendation: Convert to WebP/AVIF, resize to about 360px (2x for 171px) with srcset; expected result is 15-30KB each.
- Effort: Low | Surface: Codebase/CMS
- Verify: HEAD request shows each headshot <40KB; natural width ~360px.

### [Medium] Hero/LCP image is a CSS background (care-at-home.webp, 142KB) with no preload
styles.css sets .hero background:url('/care-at-home.webp') under a gradient; home.raw.html has no <link rel=preload as=image> and no <img>/fetchpriority. The browser discovers the LCP image only after the CSS is parsed, delaying LCP; mobile gets the same 142KB desktop-sized file (no responsive variants).
- Recommendation: Preload the hero image (<link rel="preload" as="image" href="/care-at-home.webp" fetchpriority="high">) or switch to an <img> with fetchpriority=high and srcset (e.g. 800/1366/1920 widths). Add a mobile-sized crop.
- Effort: Low | Surface: Codebase/CMS
- Verify: PSI/Lighthouse: LCP resource discovered at document level, 'fetchpriority=high' present; LCP drops.

### [Low] Service illustrations are 1024x1024 displayed at ~356x220-330 without srcset
companionship/personal-care/dementia-care/post-hospital/support-at-home/urgent-care .webp are 1024x1024 with width/height 1024; rendered 356x220 to 356x330 on mobile (crop via object-fit). companionship.webp is 80,068 bytes. No srcset/sizes in markup.
- Recommendation: Add srcset (e.g. 480/768/1024) and sizes; consider generating 4:3 crops to avoid downloading unused pixels.
- Effort: Low | Surface: Codebase/CMS
- Verify: Network panel on 390px viewport loads <=512px variants.

### [Low] Images served with Cache-Control public, max-age=0, must-revalidate
HEAD for kim-lewis-headshot.png, favicon.png, companionship.webp and care-at-home.webp: cache-control: public, max-age=0, must-revalidate. Every repeat view revalidates every static image (extra round trips, 304s).
- Recommendation: Set long-lived caching for static assets (e.g. max-age=31536000, immutable on fingerprinted files or at least 1 week) via host/Cloudflare cache rules.
- Effort: Low | Surface: Hosting/DNS
- Verify: curl -I on an image shows max-age >= 604800.

### [Info] Logo uses favicon.png (96x82 natural, rendered 37x37) with alt=""
The header/footer logo <img> is /favicon.png, natural 96x82 but width/height attributes 54x54 (aspect ratio mismatch 1.17 vs 1.0, object may be stretched/letterboxed); alt is empty but the link has text, so accessibility is fine. A separate qols-logo-clean.png is referenced (schema/og).
- Recommendation: Set width/height to the natural aspect ratio (96x82) or use a dedicated SVG logo; keep alt="" while the link has visible text.
- Effort: Low | Surface: Codebase/CMS
- Verify: Logo img attributes match natural aspect ratio.

### [Info] Content images use illustrations, not real photos of the team/clients
Service images are alt'd 'Illustration of ...'; the only photos are the two owner headshots and the hero background. Alt text on location pages is templated ('Illustration of everyday support in surprise') with lower-case place name.
- Recommendation: Fix templated alt capitalization ('Surprise') and use varied, descriptive alt text per location page; consider real local photography for E-E-A-T.
- Effort: Low | Surface: Codebase/CMS
- Verify: Location page imgs alt contain correctly capitalized city names.

## Notes
- Counts from raw/crawl-summary.json (29 pages, 81 imgs) plus live HEAD requests for sizes. No image was visually pixel-diffed.
- Task context says 2 imgs per page lack alt: verified these are alt="" (present but empty) on the logo, i.e. decorative and correct.
- File sizes sampled for 4 images only; remaining .webp files not measured.
