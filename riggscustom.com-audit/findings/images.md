# Images
Score: 42


## What works
- All 273 <img> instances in the rendered corpus have non-empty alt text.
- Images served over HTTPS with cache-control public, max-age=31536000.
- <img> tags are present in server HTML, so content images are crawlable.
- og:image and twitter:card are set; real project and owner photos are used.

## Findings
### [High] Full-resolution phone photos served to the page
Many JPEGs are 4032x3024 (MPO/multi-picture iPhone files), e.g. e6bf4a0c 3.82MB, 5ed0ad4f 3.52MB, 7831e9d1 3.42MB, a27f5274 3.26MB. 50 unique images total 61.6MB; referenced bytes are 28.4MB on home, 30.6MB on /gallery, about 15MB on each location page (sum of content-length, not a measured transfer). A test re-encode of e6bf4a0c to 900x1200 WebP q75 gave 91KB (vs 3.82MB).
- Fix: Resize to the display size (max about 1600px long edge), export WebP/AVIF, strip MPO/metadata, re-upload. (effort Medium)
- Verify: No image over 300KB; home image transfer under 2MB.
### [High] No lazy loading
0 of 273 <img> instances have a loading attribute, so below-the-fold images load eagerly.
- Fix: Add loading='lazy' decoding='async' to below-the-fold images; keep hero and logo eager. (effort Low)
- Verify: Below-fold <img> carry loading=lazy; initial requests drop.
### [Medium] No width/height or srcset on any image
0 of 273 tags have width and height attributes and 0 have srcset. Lab CLS was near zero, so layout is largely held by CSS containers, but mobile gets the same files as desktop.
- Fix: Emit intrinsic width/height and responsive srcset/sizes. (effort Medium)
- Verify: Tags include width, height, srcset.
### [Medium] Hero (LCP) image is a JS-applied CSS background, undiscoverable in server HTML
LCP element on the four tested pages is a background-image div. Home hero 05437614 (135KB, 1440x1920) does not appear in raw/home.raw.html and no preload exists. The home hero is a rotating set of several backgrounds.
- Fix: Render the first hero slide as an <img fetchpriority='high'> in server HTML, or add <link rel=preload as=image fetchpriority=high>. (effort Medium)
- Verify: Hero URL present in server HTML; Lighthouse 'LCP request discovery' passes.
### [Medium] Icons and logo are vastly oversized PNGs
Instagram icon 2000x2000, 1.24MB (on all 23 pages); logo 4167x4167, 571KB (rendered 112px); Google icon 2000x2000, 283KB; commercial PNG 1200x1200, 1.56MB. 240px WebP versions of Instagram and logo are 5KB and 11KB.
- Fix: Use SVG for icons; export logo at about 240px. (effort Low)
- Verify: Each icon/logo under 20KB.
### [Medium] Alt text is keyword-stuffed or generic
Service and home alts prefix search phrases with other cities, e.g. 'shower remodel gilbert az - Spacious modern bathroom design' and 'whole home remodel scottsdale az - ...' (the photo location is unverified). /gallery uses 'Bathrooms Remodel' 15 times.
- Fix: Describe what each photo shows; name a city only if the project was there (TO CONFIRM per photo). (effort Low)
- Verify: No 'keyword az -' prefixes; gallery alts unique.
### [Low] OG image is one portrait photo for every page
og:image db854542 is 1536x2048 (3:4), 233KB; social cards crop to about 1.91:1. No og:image:width/height.
- Fix: Create 1200x630 images, per service where possible. (effort Low)
- Verify: og:image is 1200x630 and differs on service pages.
### [Low] UUID filenames and no image sitemap entries
Image URLs are UUIDs on vibe.filesafe.space (third-party host) and sitemap.xml has no image entries.
- Fix: Use descriptive filenames if the builder allows; add image sitemap entries. (effort Medium)
- Verify: sitemap.xml lists image:loc entries.

## Notes
- Sizes are from curl -sIL content-length on 50 unique URLs (imgs, CSS backgrounds in rendered HTML, og:image); background URLs applied only via external CSS may be missed.
- No WebP/AVIF was returned even with an image/avif,image/webp Accept header: 44 JPEG, 6 PNG.
- Score is a judgement: alt coverage is good; delivery and weight are poor.
