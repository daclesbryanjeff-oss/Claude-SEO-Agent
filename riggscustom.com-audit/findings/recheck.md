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
