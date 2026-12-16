# Images (score 55/100)

## What works
- Content/gallery images use descriptive alt text (e.g. 'Custom Home Framing', 'Retail Space Build-Out 1'); 20 of 23 /OurProjects images have alt
- Homepage service/gallery images served in modern formats where processed: logo via images.leadconnectorhq.com f_webp/q_80 with srcset 320/640/768/900 (28KB PNG source -> 9.8KB webp at r_900)
- Long-cache headers (max-age=31536000) on assets.cdn.filesafe.space
- Several gallery images already webp (e.g. 69bc0b14...webp 365KB) and mid-size jpeg (490-628KB)

## Findings
### [High] /OurProjects gallery serves five raw camera originals of 4.5-6.3MB each (about 26.8MB)
Rendered currentSrc is the unprocessed assets.cdn.filesafe.space file for the 'Custom Luxury Residence' images: 6a56e825...jpg 6,333,752 B (5712x4284), 6a56e825524a...jpg 5,859,655 B, 6a56ea24...jpg 5,291,194 B, 6a56f2f1...jpg 4,782,422 B, 6a56e825 9c9b...jpg 4,542,303 B (curl -sI content-length). They display at 533x480 CSS px, so about 100x more pixels than needed. Other images on the page are 0.2-0.97MB. Severe for mobile data and LCP/page speed.

Fix: Re-upload resized (max about 1600px wide) compressed jpg/webp (target under 250KB), or use the images.leadconnectorhq.com f_webp/q_80/r_<width> resizer URL, which the site already uses for other images (168KB at r_1200 vs 490KB original). (effort Low; Codebase/CMS)
Verify: curl -sI each gallery image: content-length under 300KB; Lighthouse 'Properly size images' passes

### [Medium] Alt coverage gaps are the logo, not decorative images: logo has alt="" on every page
Every page has 3-4 imgs with empty alt (crawl: 4/20 on home, 3/3 on most others, 3/23 on /OurProjects; about 3 per page). Rendered check: these are the same logo file (69bc1515...png, 871x335) used in a hidden duplicate (0x0), the header logo (142x55 desktop, 165x63 mobile) and the footer logo (203x78). The header/footer logo is a meaningful brand image and is linked, so empty alt leaves the link without an accessible name. The 0x0 copy is hidden. Also the home hero image 6ad58c00...jpeg (434x427 photo, alt empty, lazy) likely content, not decorative.

Fix: Set alt='Prestige Carpentry logo' on header/footer logos (or aria-label on link); add alt to the homepage photo at 6ad58c00...jpeg describing it. (effort Low; Codebase/CMS)
Verify: Rendered DOM: no visible img without alt except explicitly decorative ones

### [Low] Gallery alt text is generic, numbered and duplicated
Alts like 'Custom Luxury Residence 4' appear twice, '... 6' twice on /OurProjects; homepage uses 'Custom luxury residence framing photo 1..4', 'Multi-unit development framing photo 1..4'. Keyword-ish but not descriptive, no location.

Fix: Write unique descriptive alts (e.g. 'Wood-framed second-storey addition under construction, Tucson AZ' TO CONFIRM actual project/location). (effort Low; Codebase/CMS)
Verify: Unique alt per image

### [Medium] Same image files reused across different gallery categories
e.g. 69bab6e80d06db2e87bb1572.jpeg is both 'Multi-Unit Residential Development 3' and 'Kitchen and Living Room Renovation 3'; 69bc0bab...webp is both 'Desert Estate Framing 3' and 'Retail Space Build-Out 2'; 69bc0b14...webp is 'Desert Estate Framing 2' and 'Retail Space Build-Out 3'; 69bab6e8dac58449bbc7db50.jpeg is 'Custom Home Framing' and 'Second story addition photo 2'. Captions/alts misdescribe the same photo, and portfolio credibility suffers.

Fix: Use distinct photos per project category, or correct the labels. (effort Medium; Codebase/CMS)
Verify: Each gallery src is unique and matches its label

### [Medium] Legacy PNG used for photos
Photographic images are PNG: 69b1e9d98cb259abc64b2c2d.png 966,892 B for an 800x600 image ('Second story addition photo 4'); service-card pngs 800x600/900x675. PNG is inefficient for photos (about 4-5x the size of jpeg/webp).

Fix: Convert to webp/jpeg q80; or use the f_webp resizer URL. (effort Low; Codebase/CMS)
Verify: content-type image/webp or jpeg; size under 150KB

### [Low] Missing width/height attributes (CLS risk) and inconsistent lazy loading
All 20 homepage imgs and 23 /OurProjects imgs have no width/height attributes (wa/ha null). Logo images are loading=lazy (including the above-the-fold header logo, hidden copy 0x0), while gallery images have loading=auto (not lazy), so below-fold gallery images load eagerly. Measured CLS stays low (0.04-0.05 desktop).

Fix: Add width/height (or aspect-ratio); set logo/hero to eager (fetchpriority=high on LCP) and below-fold gallery to lazy. (effort Low; Codebase/CMS)
Verify: No lazy on LCP image; lazy on below-fold; dimensions present

## Notes
- Sample sizes from curl -sI through proxy on assets.cdn.filesafe.space and images.leadconnectorhq.com; the image counts from live rendered DOM (Playwright) and crawl-summary.json.
- Formats seen: jpg/jpeg (majority), png (logo, service cards, some gallery), webp (3 gallery files plus resizer-served srcset).
- Alt-missing counts: 4 on home, 3 on most pages, 3 on /OurProjects, which are the logo copies, not decorative photos (except one home photo).
