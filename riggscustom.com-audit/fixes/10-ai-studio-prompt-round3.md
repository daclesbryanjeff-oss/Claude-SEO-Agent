# AI Studio prompt, round 3: photo GPS removal + remaining fixes (riggscustom.com)

Checked 2026-12-30. The GoHighLevel image service (images.leadconnectorhq.com) keeps the GPS data in every format (WebP, AVIF, JPEG). The photos therefore have to be re-encoded by the site's own build and served from the site itself. The 17 old files still have to be deleted by hand from the media library afterwards.

```text
Please make these fixes to the Riggs Custom Renovations website (riggscustom.com). Do not change any wording, prices, reviews, phone, email, licence number or design except as described.

1. REMOVE GPS LOCATION DATA FROM 17 PROJECT PHOTOS (privacy – most important)
These 17 photos still contain the GPS location where they were taken (EXIF metadata). The image resizing service keeps that data, so the photos must be re-encoded without metadata and served from this site.

a) Create a build-time script (for example scripts/clean-images.mjs, run before the Vite build) that, for each URL below:
   - downloads the image,
   - re-encodes it WITHOUT any metadata (EXIF, GPS, XMP, IPTC) using sharp, e.g.
       await sharp(buf).rotate().resize({ width: 2000, withoutEnlargement: true }).webp({ quality: 80 }).toFile(out)
     (.rotate() applies the orientation first; sharp drops all metadata unless .withMetadata()/.keepMetadata() is called – do NOT call either),
   - also creates 480, 828 and 1600px wide versions,
   - saves them to /public/images/projects/ with a descriptive file name (e.g. bathroom-after-homepage-828.webp).
b) Replace every reference to these 17 photos across the whole site (img src, srcset, preload links, CSS backgrounds, before/after sliders, JSON-LD image fields, og:image) with the new self-hosted /images/projects/... files. Keep the existing alt text, width/height, loading="lazy" and fetchpriority settings.
c) If the build cannot download files or cannot use sharp, STOP and tell me – do not keep the old URLs and do not pretend it worked.

The 17 photos (current URLs):
https://files.leadconnectorhq.com/file/6b3463d342f16ea2b4ab1870/bathroom-gallery.jpg
https://files.leadconnectorhq.com/file/6b3463d39c6e341a5f97d6c1/bathroomgallery1.jpg
https://files.leadconnectorhq.com/file/6b3463d364d9377c0520982e/bathroomgallery2.jpg
https://files.leadconnectorhq.com/file/6b3463d39c6e341a5f97d6cc/bathroomgallery3.jpg
https://files.leadconnectorhq.com/file/6b3463d3666e5342578491b7/bathroomgallery4.jpg
https://files.leadconnectorhq.com/file/6b3463d39c6e341a5f97d6d6/bathroom-contact-gallery.jpg
https://files.leadconnectorhq.com/file/6b3463d6106016a016a29ca7/shower-remodel-gallery-bathroom-page-testimonials.jpg
https://files.leadconnectorhq.com/file/6b3463d79c6e341a5f97d756/bathroom-before-homepage.jpg
https://files.leadconnectorhq.com/file/6b3463d839728eea0459b641/bathroom-after-homepage.jpg
https://files.leadconnectorhq.com/file/6b3463d80d9ed86d4be14a96/full-home-before-homepage.jpg
https://files.leadconnectorhq.com/file/6b3463d80d9ed86d4be14aaa/full-home-renovation-gilbert-full-home-renovation-page.jpg
https://files.leadconnectorhq.com/file/6b3463d82af8f74da2d076d6/whole-home-remodel-scottsdale-full-home-renovation-page.jpg
https://vibe.filesafe.space/1780881396095245587/attachments/130982d6-65f5-4205-8256-7e92aa83afe9.jpg
https://vibe.filesafe.space/1780881396095245587/attachments/1ed49118-5874-4480-96f4-b5969b938b93.jpg
https://vibe.filesafe.space/1780881396095245587/attachments/241d52b8-d68f-440b-9487-6766542f87c8.jpg
https://vibe.filesafe.space/1780881396095245587/attachments/587e8797-3658-4bdf-92aa-dbea1c406e40.jpg
https://vibe.filesafe.space/1780881396095245587/attachments/a6b7b09d-ed5d-4bad-b7ff-c4725b494912.jpg

2. HOMEPAGE TRUST BADGES
The homepage shows "15+ Years Experience", "5.0 Rating" and "Hundreds of Projects".
   - "5.0 Rating": link it to the Testimonials page (/testimonials) and change the label to "5.0 Google Rating".
   - "15+ Years Experience" and "Hundreds of Projects": replace with these exact values: [YEARS] and [NUMBER OF PROJECTS]. If I left these in brackets, remove those two badges instead.

3. REAL 404 STATUS (only if the hosting supports it)
Unknown URLs and /locations/<anything other than the 8 real cities> already show "Page not found" with noindex. If the hosting or prerender layer can return HTTP status 404 for them, enable it. Also put <meta name="robots" content="noindex, follow"> directly in the prerendered HTML for /thank-you and the 404 page, and remove the canonical tag from those two in the prerendered HTML. If this is not possible on this platform, tell me and leave the current script in place.

After the changes, publish the site and tell me which steps worked.
```

## Before pasting
- **Trust badges:** replace `[YEARS]` and `[NUMBER OF PROJECTS]` with the real numbers. If you're not sure of them, leave the brackets in and the builder will remove those badges.

## After the builder finishes, do this yourself
1. In the GoHighLevel **media library**, delete the 17 photos listed in the prompt, plus the 17 older originals from my earlier list, which still load.
2. Open one old link in a browser, e.g. `https://vibe.filesafe.space/1780881396095245587/attachments/130982d6-65f5-4205-8256-7e92aa83afe9.jpg`. It should no longer load.
3. Ask for a re-audit. I'll check every photo on the site for GPS data again.

## Not included in this prompt
- **City pages:** they need real local facts from the owner, such as projects completed in each city, neighbourhoods, permit notes and a real review. If AI Studio writes them without those facts, it will invent details.
