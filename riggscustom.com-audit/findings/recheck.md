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
