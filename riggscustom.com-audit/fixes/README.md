# Ready-to-Paste Fix Kit: riggscustom.com

The website is built on **GoHighLevel**. Every change below is made in the GoHighLevel site editor, except the off-site tasks.

## Before you paste: TO CONFIRM with the owner

Anything marked `TO CONFIRM`, and the list in `audit-data.json` → `fix_kit.unconfirmed_facts`, must be checked with the owner first. Never publish a guessed review, rating, price, year or address.

- **Testimonials:** whether "Sarah & Mike T." and "David R." are real, and which city each one is from.
- **Email:** which public address to use, info@riggscustom.com or the Gmail address.
- **Experience claims:** years in business ("15+ Years" vs "8 years"), "5.0 Rating" and "Hundreds of Projects".
- **Licence:** ROC #359112 status and licence class, checked on the Arizona Registrar of Contractors website.
- **Address:** whether to show a street address. A directory lists 2450 S Gilbert Rd #100. Also check the BBB city (Tempe vs Chandler).
- **Google Maps link:** that it opens the business's own profile.

## Files

| # | File | Where it goes | Ready? |
|---|---|---|---|
| 1 | `01-organization-schema.jsonld` | Site-wide head code, wrapped in a JSON-LD script tag (type application/ld+json). First remove the current business, Review and duplicate Organization blocks. | After confirming the email |
| 2 | `02-page-schema.jsonld` | Each `/locations/*` page head. It is written for Chandler; change the city and URL for each page. | After the canonical fix |
| 3 | `03-robots-or-llms.txt` | Settings → robots.txt (add the Sitemap line), and llms.txt. | robots.txt yes; llms.txt after TO CONFIRM items |
| 4 | `04-titles-and-descriptions.csv` | Each page's SEO settings: title and description. | Yes, except rows marked TO CONFIRM |
| 5 | `05-copy-and-offsite.md` | Copy fixes, testimonial clean-up, city-page rewrite plan, off-site profiles. | Copy fixes yes; trust facts after confirming |
| 6 | `06-about-page-schema.jsonld` | The /about page head. | After confirming facts |

## Photos (privacy)

Remove the location data from every project photo before uploading it again. On iPhone, turn off Location in the share options, or export the photos without metadata. Then delete the original uploads from the media library.

## Quick checks after publishing

1. Use View Source on each page. The `rel="canonical"` link should show that page's own address, not the homepage.
2. Open `/locations/zzz`. It should show "page not found" (404), not a city page.
3. Click the email link in the header. It should open the address shown.
4. Run Google's Rich Results Test on the home page and one service page. There should be 0 errors and no Review on the business.
5. In Google Search Console, use URL Inspection on a city page. The rendered HTML should show the page content.
