# Images (score: 40)

Scope: 31 crawled pages, 56 image files, rendered sizes at 1440x900 and 390x844.

## What works
- Every <img> in the prerendered HTML of the crawled pages has an alt attribute; only 3 of 424 are empty. No alt differences between prerendered and rendered DOM for matching src.
- Below-the-fold images mostly use loading=lazy. Home hero uses eager plus fetchpriority=high; service and city hero LCP images have fetchpriority=high.
- Image responses send Cache-Control max-age=31536000.
- Many project photos are real on-site work with descriptive alt (chandelier, bathroom pendants, panel upgrade, Emporia EV charger).
- og:image and twitter:image are present and return 200 (WebP 1360x1020).

## Findings

### [High] Project photos publish GPS location EXIF
11 live JPEG files on assets.cdn.filesafe.space contain GPS latitude/longitude tags (presence only checked; values never read; downloads deleted): 6a8faecaef6b.., 6a8fb11ee20c.., 6a8fb11eef6b.., 6a8fb450e20c..(a32, a40, a44, a4d, a56), 6a8fb4514fe7.., 6a8fb4524fe7.., 6a8fb452e20c..a80. Full names in images.json notes. These appear to be photos of residential jobs, so customers' home locations may be exposed.
- Fix (Low, Codebase/CMS): Strip all EXIF/GPS from originals (keep orientation applied), re-upload, delete the old files from the media library so old URLs stop serving, and turn off location tagging on the job camera phone.
- Verify: Download each new URL and confirm no GPS IFD (exiftool -gps:all returns nothing); old URLs return 404/403.

### [High] Images are served at full size with no responsive variants
0 srcset and 0 <picture> in 424 prerendered <img> tags. A full scroll of the home page loads about 15.9 MB of unique image files (service page 8.9 MB, Glendale page 11.1 MB). Examples at 390 px wide: 6a8bed91 owner photo 2,096 KB PNG shown 368x548; 6d372bdc and 67e9b713 service cards 1,456 KB PNG 1200x1200 shown 368x500; footer Instagram icon 579 KB 1200x1200 shown 24x24.
- Fix (Medium, Codebase/CMS): Export WebP/AVIF at display sizes (cards about 800 px, under 100 KB; icons as SVG) and add srcset/sizes. The GHL resize proxy works: https://images.leadconnectorhq.com/image/f_webp/q_80/r_768/u_<original> returned 63 KB for the 1,223 KB panel PNG. Local 800 px WebP q80 re-encoding of all 56 files totals 2.8 MB versus 25.9 MB originals.
- Verify: Home page full-scroll image transfer under 2 MB at 390 px; no single image over 200 KB.

### [High] LCP image on service and city pages is over 1 MB
Mobile 390x844 lab run: /electrical-panel-upgrades/ LCP element is 846039cf PNG 1,223 KB; /electrician-glendale-az/ LCP is c1598f0c, 1,087 KB (JPEG data under a .png name). Lab LCP 1.1 to 1.4 s on a fast unthrottled sandbox connection, so it will be much slower on mobile networks. City hero files e5c751c6 (1,147 KB) and 7abfc6a5 (1,108 KB) are similar.
- Fix (Low, Codebase/CMS): Serve a WebP hero about 800 px for mobile (under 120 KB) with srcset; keep fetchpriority=high.
- Verify: PageSpeed Insights mobile: LCP image under 150 KB and LCP under 2.5 s.

### [Medium] No width/height attributes on any image
0 of 424 <img> tags set width. Lab CLS was 0.118 on /electrical-panel-upgrades/ mobile (above the 0.1 threshold, single run; cause not isolated); other pages 0.00 to 0.03.
- Fix (Low, Codebase/CMS): Add intrinsic width and height (or CSS aspect-ratio) to all images.
- Verify: All img tags have width/height; CLS under 0.1 in repeated runs.

### [Medium] AI-generated images presented as local or work photos
12 files carry C2PA trainedAlgorithmicMedia metadata. Google/SynthID or Google markers: the city aerial heroes (for example c1598f0c, 7abfc6a5, e5c751c6), blog image 3d48717a (an electrician who does not look like the owner, alt 'Electrician troubleshooting a residential electrical issue in Sun City, AZ') and background 4f206236. 6a8bed91, used as the owner portrait (alt 'Jason Walls, owner...'), carries an OpenAI marker, so it was generated or edited with AI (TO CONFIRM which).
- Fix (Medium, Codebase/CMS): Replace with real photos of Jason, the crew, truck and local jobs; where AI art stays, do not present it as a real technician or job, and change alt to describe an illustration.
- Verify: Recheck for C2PA trainedAlgorithmicMedia on portrait and work images.

### [Medium] Some alt text does not match the picture or is generic or keyword-stuffed
On /electrical-panel-upgrades/ adecf094 is a photo of the owner beside the truck but the alt is 'Professional electrician working on a residential electrical panel'; 6a8d54d4 (truck photo) has the same wording on an about-style placement. 6a8fb11ee20cab..312f2 is an unattended open panel, alt says an electrician is troubleshooting. 622f0bd7 is house keys, alt 'Real Estate Electrical Repairs'/'same-day residential electrical repair'. About ten gallery photos share generic alts such as 'Completed electrical installation by Four Walls Electric'. Service card alts repeat '<Service> - Four Walls Electric serving Glendale, AZ'.
- Fix (Low, Codebase/CMS): Describe what is visible (equipment, job, room); add city only when the photo was taken there.
- Verify: Spot-check gallery and service pages: each alt is unique and matches the image.

### [Low] Owner truck photo is upscaled and heavily cropped on mobile
adecf094 is 871x335 but rendered at 390x549 (service page) and 390x578 (city page) with object-fit: cover, so it is upscaled about 1.7x and only the middle strip shows. The gallery also forces portrait photos into 1258x600 landscape slides on desktop.
- Fix (Low, Codebase/CMS): Supply a portrait crop for mobile or use an aspect ratio matching the source.
- Verify: Screenshot at 390 px shows truck and owner uncropped and sharp.

### [Low] File names and formats do not match; heavy PNG photos
Several .png URLs under vibe.filesafe.space/.../assets/ contain JPEG data; photos are stored as PNG up to 1.5 MB; file names are random hashes. vibe PNGs return image/png even when the request accepts WebP/AVIF (no format negotiation).
- Fix (Low, Codebase/CMS): Upload photos as WebP with correct extension and descriptive names where the builder allows.
- Verify: Content type and extension agree; no photographic PNGs.

### [Low] og:image is 4:3 WebP and identical on all pages
All 31 pages use 6a8d54d4 (1360x1020, 341 KB WebP). 4:3 is cropped in 1.91:1 link previews and some consumers handle WebP poorly.
- Fix (Low, Codebase/CMS): Make a 1200x630 JPG under 200 KB; use page-specific images for service and city pages.
- Verify: Sharing debugger shows an uncropped preview.

## Notes and limits
- GPS files: 6a8faecaef6b5f0786c26d56.jpeg; 6a8fb11ee20cab63727312f2.jpeg; 6a8fb11eef6b5f0786c2a3cf.jpeg; 6a8fb450e20cab6372735a32.jpeg; 6a8fb450e20cab6372735a40.jpeg; 6a8fb450e20cab6372735a44.jpeg; 6a8fb450e20cab6372735a4d.jpeg; 6a8fb450e20cab6372735a56.jpeg; 6a8fb4514fe74193540421b2.jpeg; 6a8fb4524fe74193540421d5.jpeg; 6a8fb452e20cab6372735a80.jpeg
- 56 image URLs checked by live GET on allowed hosts. Downloads deleted. No coordinates were read out, printed or stored.
- Image sitemap entries: none in sitemap.xml (Info).
- LCP/CLS are single unthrottled lab runs through a proxy, not field data.
