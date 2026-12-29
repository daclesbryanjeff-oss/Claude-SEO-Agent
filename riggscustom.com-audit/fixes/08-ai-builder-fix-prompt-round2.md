# Fix prompt, round 2: images, 404 pages, thank-you page, llms.txt (riggscustom.com)

Copy everything inside the box into the GoHighLevel AI Studio / site builder chat. It covers what re-check 2 (2026-12-29) found still open.

```text
Please make these fixes to the Riggs Custom Renovations website (riggscustom.com). Do not change any text, reviews, phone number, email, licence number or design except as described.

1. IMAGES – make every page load fast on phones
   All photos are currently the full-size originals from vibe.filesafe.space (up to 3.8MB, 4032x3024). The GoHighLevel image service can serve smaller WebP versions:
   https://images.leadconnectorhq.com/image/f_webp/q_80/r_<WIDTH>/u_<ORIGINAL_IMAGE_URL>
   a) For every content photo (hero, gallery, before/after sliders, service and location page photos), use that service instead of the original URL, with srcset widths 480, 828 and 1600, e.g.
      <img src="https://images.leadconnectorhq.com/image/f_webp/q_80/r_828/u_<URL>"
           srcset="https://images.leadconnectorhq.com/image/f_webp/q_80/r_480/u_<URL> 480w,
                   https://images.leadconnectorhq.com/image/f_webp/q_80/r_828/u_<URL> 828w,
                   https://images.leadconnectorhq.com/image/f_webp/q_80/r_1600/u_<URL> 1600w"
           sizes="(max-width: 768px) 100vw, 50vw"
           width="1600" height="1200" loading="lazy" decoding="async" alt="...">
      Use the image's real aspect ratio for width/height.
   b) The first (hero) image on each page: do NOT lazy-load it; use loading="eager" and fetchpriority="high", r_828 on mobile and r_1600 on desktop, and preload it in the <head>.
   c) Every other image (below the first screen): loading="lazy" and decoding="async".
   d) Icons and logo: the logo, favicon, Instagram/Facebook/Google icons are 2000-4167px PNGs (up to 1.2MB). Serve them at the size they are shown (e.g. r_96 or r_192) or replace them with SVG.
   e) Keep all existing alt text.

2. PAGE NOT FOUND (404)
   Unknown URLs such as /locations/zzz and /made-up-page currently show a normal page with the homepage title and robots "index, follow".
   a) In the router, only these location slugs may render a location page: gilbert, chandler, mesa, tempe, scottsdale, queen-creek, apache-junction, phoenix. Any other /locations/<slug> must render the NotFound page.
   b) Add a catch-all route (path="*") that renders a NotFound page for every other unknown URL.
   c) The NotFound page: heading "Page not found", short text, and links to Home, Services and Contact. Set its <title> to "Page Not Found | Riggs Custom Renovations" and add <meta name="robots" content="noindex, follow">. Remove any canonical tag from it.
   d) If the hosting/prerender layer supports it, return HTTP status 404 for these URLs.

3. THANK-YOU PAGE
   /thank-you still has the homepage title and robots "index, follow". Set on /thank-you only:
   <title>Thank You | Riggs Custom Renovations</title>
   <meta name="robots" content="noindex, follow">
   Make sure this is in the prerendered HTML too, not only after JavaScript runs.

4. LLMS.TXT
   Publish a plain-text file at https://riggscustom.com/llms.txt with exactly this content:

   # Riggs Custom Renovations

   > Home remodeling contractor based in Chandler, Arizona, founded by Tanner Riggs. Riggs Custom Renovations LLC offers kitchen, bathroom and full home remodeling, flooring, interior painting and commercial renovation in the Phoenix East Valley.

   ## Business facts
   - Legal name: Riggs Custom Renovations LLC
   - Arizona ROC license: #359112
   - Phone: (480) 463-6651
   - Email: info@riggscustom.com
   - Hours: Monday to Friday, 8:00 AM to 5:00 PM
   - Areas served: Chandler, Gilbert, Mesa, Tempe, Scottsdale, Queen Creek, Apache Junction, Phoenix
   - Free estimates

   ## Services
   - [Kitchen remodeling](https://riggscustom.com/services/kitchen-remodeling)
   - [Bathroom remodeling](https://riggscustom.com/services/bathroom-remodeling)
   - [Full home renovation](https://riggscustom.com/services/full-home-renovation)
   - [Flooring installation](https://riggscustom.com/services/flooring)
   - [Interior painting](https://riggscustom.com/services/interior-painting)
   - [Commercial renovation](https://riggscustom.com/services/commercial-renovation)

   ## Company
   - [About Tanner Riggs](https://riggscustom.com/about)
   - [Project gallery](https://riggscustom.com/gallery)
   - [Service areas](https://riggscustom.com/locations)
   - [Contact and free estimate](https://riggscustom.com/contact)

   Serve it with Content-Type text/plain and HTTP 200.

After the changes, publish the site.
```

## Do these yourself (the AI builder can't)

1. **Remove the photo location data. This is the most important item.** The image service shrinks the photos, but it keeps the GPS location (tested: a 3.4 MB photo came back as a 430 KB WebP that still had GPS data). The original files also stay public. For each of the 16 affected photos, which are mostly the iPhone shots in the gallery and on the homepage:
   1. On iPhone, Share → Options → turn off **Location**, then save or export the photo. On a computer, use any EXIF remover.
   2. Upload the clean photo and swap it into the page.
   3. **Delete the original** from the media library, so its old public link stops working.
2. **Homepage badges.** Keep "15+ Years Experience", "5.0 Rating" and "Hundreds of Projects" only if they're true and can be backed up. For example, link "5.0 Rating" to your Google reviews, or give a real project count. Otherwise remove them.
3. **Town pages.** Send the builder real details for each town to add: projects completed there with photos, the neighbourhoods you work in, local permit notes, and a real review from that town.
4. **Google Search Console.** Submit the sitemap, then use URL Inspection → Request indexing on each town page.
