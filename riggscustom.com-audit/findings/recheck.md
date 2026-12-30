# Re-check 1 (2026-12-29)

Fresh crawl of all 23 sitemap URLs: the server HTML via curl and a Playwright render at 390px. I also read the live JavaScript bundle and checked all 44 live images for EXIF data.

**Score: 48 → 58**

## Fixed
- Canonical: 23/23 pages now point to themselves (16 were fixed). og:url matches on all pages.
- Testimonials: "Sarah & Mike T." and "David R." are no longer on the city pages. /testimonials now loads the GoHighLevel review widget (iframe).
- Email: the header mailto is now info@riggscustom.com on all pages.
- Review JSON-LD: removed. sameAs now lists Facebook, Instagram and BBB.
- Labels: the mobile menu and floating call buttons now have aria-labels.
- Gallery: image alt text is now short category labels.

## Not fixed
- Photos with GPS EXIF: 16 of 44. Total image weight is 57 MB, and 16 images are over 1 MB.
- Lazy loading: almost none (2 lazy images on the homepage). No width or height set on images.
- Contact form: still no response.ok check, and sms_consent is still not in the payload (bundle index-DD0neqCJ.js).
- City pages: still 100% identical once the city is normalised (563–579 words).
- Titles: /services, /locations, /privacy-policy and /terms-and-conditions still use the homepage title and description.
- robots.txt: still no Sitemap line. llms.txt still returns 404.
- Soft 404: /locations/zzz returns 200. /thank-you returns 200 and is index,follow.
- Mobile: the service and location pages are still 409px wide at a 390px viewport.
- Trust claims: "15+ Years", "5.0" and "Hundreds of Projects" are still not backed up. FAQ answers are still not in the HTML.

Performance and the grounding queries were not re-run.

# Re-check 2 (2026-12-29, after the AI-builder prompt)

**Score: 58 → 62** (first audit: 48)

## Fixed
- Titles: /services, /locations, /privacy-policy and /terms-and-conditions now have their own titles and descriptions. No duplicate titles remain.
- robots.txt: now `User-agent: * / Allow: / / Sitemap: https://riggscustom.com/sitemap.xml`.
- Contact form (bundle index-vnuwNIAq.js): now checks `if(!E.ok) throw`, and `sms_consent:c` is in the payload.
- FAQ: answers are now in the page HTML. Home 5/5, service pages 3/3 or 5/5.
- Schema: one business @id (#business), and all @id references resolve.
- Mobile: page width is now 390–392px at a 390px viewport (was 409px).

## Not fixed
- Photos: 16 of 44 still carry GPS EXIF. Same original files, 57 MB.
- Images: lazy loading only on 2 homepage images; no width or height anywhere.
- Soft 404: /locations/zzz and /made-up-page return 200 with index,follow and the homepage title.
- /thank-you: still index,follow with the homepage title (it is correctly absent from the sitemap).
- City pages: 661–680 words each, still 100% identical once the city is normalised.
- Trust claims: the "15+ Years", "5.0" and "Hundreds of Projects" badges are unchanged.
- llms.txt: still 404.

Performance was not re-measured, because the images are unchanged.

# Re-check 3 (2026-12-29, after the round-2 builder prompt)

**Score: 62 → 68** (first audit: 48)

## Fixed
- Images: every content photo is now served through images.leadconnectorhq.com as WebP, with srcset 480/828/1600. All images have width and height set, and images below the first screen are lazy-loaded.
- Hero image: now preloaded with fetchpriority=high. No page references the full-size originals any more.
- Mobile speed (lab median of 3; 4x CPU, 150 ms RTT, 1.6 Mbps):

  | Page | Before | Now |
  |---|---|---|
  | / | 5.9 s | 2.3 s |
  | /services/kitchen-remodeling | 8.9 s | 3.0 s |
  | /locations/mesa | 9.8 s | 2.9 s |
  | /gallery | 106.2 s | 3.1 s |

  CLS is 0 on all four pages, and each page now transfers 0.37–0.78 MB.
- llms.txt: now live (200, text/plain).

## Not fixed
- GPS: 17 of 43 served WebP photos still carry GPS EXIF. The image service keeps it, and the original files are unchanged.
- Soft 404: /locations/zzz and /made-up-page still return 200 with index,follow, the homepage title and a canonical to /.
- /thank-you: still index,follow with the homepage title.
- City pages: still 100% identical once the city is normalised.
- Trust badges: unchanged.
- Favicon: still the 4167px original PNG. A 2.0 MB PNG on assets.cdn.filesafe.space is also still served as the original.

# Re-check 4 (2026-12-29)

**Score: 68 → 68** (Technical: 70 → 72)

## Half fixed
- /locations/zzz and /made-up-page: the browser now renders "Page Not Found | Riggs Custom Renovations" with noindex, follow and no canonical.
- /thank-you: the browser now renders "Thank You | Riggs Custom Renovations" with noindex, follow.
- But the prerendered HTML served to Googlebot and other crawlers, checked with both a Chrome and a Googlebot UA, is unchanged: the homepage title, index,follow, canonical to /, and status 200.

## Not fixed
- GPS: 17 of 43 served photos still carry GPS. All 49 photo files are the same as before.
- City pages: still 100% identical once the city is normalised.
- Trust badges: unchanged.

# Re-check 5 (2026-12-30)

**Score: 68 → 69** (Images: 66 → 70; On-Page: 74 → 75)

## Fixed
- Gallery alt text: 24 unique, specific descriptions across 27 images.
- Favicon: now served as a resized 32px PNG.
- The 2 MB chat-avatar PNG is no longer in the page HTML.

## Done, but the problem remains
- All 17 GPS photos were swapped for new files: 12 on the GHL media library with descriptive names, and 5 new files on vibe.filesafe.space.
- But all 17 new copies still carry GPS EXIF.
- The 17 old original files still return 200, so they are still public.

## Not fixed
- Prerendered HTML for /locations/zzz, /made-up-page and /thank-you (Googlebot UA): still homepage title, index,follow and canonical to /.
- City pages: still 100% identical.
- Trust badges: unchanged.

# Re-check 6 (2026-12-30 08:06 UTC)

**Score: 69, no change.**

- Home HTML is byte-identical to re-check 5. The bundle is unchanged (index-Iih15-o0.js) and all 50 image files are unchanged.
- Browser render (Playwright, 10 pages): the same 17 of 40 photos still carry GPS. The 17 old originals still return 200.
- Crawler HTML: Cloudflare `cf-cache-status: HIT`, `age: 20844`, `last-modified 02:14 UTC`. /locations/zzz, /made-up-page and /thank-you still have the homepage title, index,follow and canonical to /.
- City pages and trust badges: unchanged.

# Re-check 7 (2026-12-30 08:08 UTC)

**Score: 69, no change.** Home HTML is byte-identical to re-check 6, and all 50 image files are unchanged. 17 of 49 served images still carry GPS, and the old originals still return 200. Crawler HTML for the 404 and thank-you pages is unchanged. City pages and trust badges are unchanged.

# Re-check 8 (2026-12-30 14:24 UTC)

**Score: 69, no change** (Technical: 72 → 75; AI Search: 68 → 69; overall 69.35)

## Mostly fixed
- All 23 pages have a new inline <head> script. For /thank-you and any path not in the 23 public routes, it sets meta robots to "noindex, follow" and the correct title before the app boots. The app then removes the canonical.
- Remaining: the raw HTML still says index,follow with a canonical to / until the script runs, and the HTTP status is still 200.

## Not fixed
- GPS: 17 of 49 served images still carry GPS. All 50 image files are the same as before, and the old originals still return 200.
- City pages: still 100% identical once the city is normalised.
- Trust badges: unchanged.
