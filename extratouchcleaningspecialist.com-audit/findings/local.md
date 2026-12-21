# Local SEO findings (score: not scored)

**Type:** service-area business, home services (cleaning). Free tier; GBP, Yelp and citations not verified (WebSearch unavailable, yelp.com unreachable).

## What works
- Name, address and phone are consistent across visible text and JSON-LD on every page
- JSON-LD includes address, geo to 5 decimals, telephone, email and openingHoursSpecification
- Links to Google Maps place, Yelp and Facebook; geo matches the Maps place coordinates
- Click-to-call phone and booking CTA on every page; hours Mon-Fri 10:00-16:00 in schema
- Homepage H2 mentions Sandy, UT; 12 service areas listed
- About page says family-owned and nearly a decade serving Sandy

## Findings

### [High] No review content or aggregateRating on-site
/reviews renders 175 words that are only nav, CTAs and footer; no review text or star rating visible in the rendered DOM. The review widget may be blocked in the sandbox (TO VERIFY in a real browser). Homepage JSON-LD has no aggregateRating/review.

**Fix:** Embed real Google/Yelp reviews as crawlable text (named, dated excerpts, with service and city), add a review-request flow after each job, respond to every review. Add aggregateRating schema only if it matches visible reviews. (effort Medium, Codebase/CMS)
**Verify:** Load /reviews in a real browser and check whether reviews appear; view-source for review text

### [High] Homepage-only schema; no areaServed, sameAs, or service nodes
JSON-LD exists only on the homepage (WebSite + HomeAndConstructionBusiness). It has no areaServed, sameAs (Google, Yelp, Facebook), priceRange, image or aggregateRating. Inner pages have none. Telephone is '8016749509' with no +1 or formatting. Geo is 5 decimals (40.55124,-111.87864), which is good.

**Fix:** Add areaServed (the 12 areas), sameAs for the three profiles, telephone '+1-801-674-9509', image, and Service nodes on service pages. Consider a LocalBusiness subtype that fits cleaning (HomeAndConstructionBusiness is acceptable but generic). (effort Low, Codebase/CMS)
**Verify:** Rich Results Test / Schema validator on home and /carpet-cleaning

### [High] Service areas exist only as homepage text; no location or dedicated service pages
The 12 areas (Sandy, Draper, Midvale, Cottonwood Heights, White City, Union, Alta, Willow Creek, Granite, Bell Canyon, Little Cottonwood, Eastridge) are listed only on the homepage. Only 5 indexable pages exist. Dedicated service pages are the top local organic factor (Whitespark 2026). Services such as air duct, dryer vent, tile and grout, stain removal, and water damage are subsections of 2 pages.

**Fix:** Build one page per core service (carpet, air duct and dryer vent, tile and grout, water damage) and unique city pages for the top 4-6 areas (Sandy, Draper, Midvale, Cottonwood Heights). Include local detail, FAQs and real job photos; avoid swapping only the city name (doorway risk). Drop or merge sub-areas that are not real cities, such as Alta, Granite and Eastridge, unless they are actually served (TO CONFIRM). (effort High, Codebase/CMS)
**Verify:** Count indexable service and location URLs in the sitemap

### [Medium] Street address shown on a service-area business
The address 440 E 11000 S, Sandy, UT 84070 appears in schema and in the page markup on every page, and the site links a Google Maps place. The business serves customers at their homes (the area list indicates this). Whether the address is a home or shop is unknown (TO CONFIRM). Google's guidelines say service-area businesses without a customer-facing location should hide the address in the GBP.

**Fix:** If the address is a home or non-public premises, hide it in the GBP (set service areas) and remove it from visible text and schema streetAddress, keeping locality and region. If it is a real shop, keep it and say so (hours, directions). (effort Low, Off-Site Accounts)
**Verify:** Check GBP: address hidden and service areas listed; compare with the site

### [High] No IICRC, insurance, guarantee or licence trust signals
Searching the rendered pages found no mention of IICRC, insured, licensed or guarantee. The footer shows an empty 'License #' label. The only trust terms are 'family-owned' and 'nearly a decade' (about-us). For carpet, vent and water-damage work these are key conversion and E-E-A-T signals.

**Fix:** Add IICRC certification only if held (TO CONFIRM), plus insurance/bonding, any guarantee, and the licence number (or remove the empty 'License #' label). Add before/after photos with captions and technician bios. (effort Low, Codebase/CMS)
**Verify:** Confirm credentials with the owner; check the IICRC Certified Firm locator (TO CONFIRM)

### [Medium] Broken internal link /house-cleaning (404) affects crawl and local relevance
The homepage link labelled 'Floor & Vent Cleaning' points to /house-cleaning, which returns a Duda not-found page. The correct URL is /floor-and-vent-cleaning.

**Fix:** Repoint the link to /floor-and-vent-cleaning. (effort Low, Codebase/CMS)
**Verify:** Crawl homepage links; expect no 404

### [Medium] Weak local keywords in titles and headings
The homepage title is 'Extra Touch Cleaning | Your Partner for a Clean Home', with no service or city. The /floor-and-vent-cleaning title has the typo 'Flloor'. Two H1s appear on the carpet and floor pages. The homepage H2 does mention 'Carpet Cleaning needs in Sandy, UT'.

**Fix:** Rewrite titles as 'Carpet and Air Duct Cleaning in Sandy, UT | Extra Touch', fix the typo, and use one unique H1 per page. (effort Low, Codebase/CMS)
**Verify:** Re-crawl titles and H1s

### [Medium] NAP consistent on site; off-site citations not verified
Phone (801) 674-9509 and the address 440 E 11000 S, Sandy, UT 84070 match between visible text, schema and the page markup. The GBP place link has coordinates 40.5512554,-111.8786121, which match the schema geo (40.55124,-111.87864). Yelp and Google profiles could not be fetched (WebSearch unavailable; yelp.com not resolvable from this sandbox), so the NAP, rating and review count there are unverified. The email is a yahoo.com address.

**Fix:** Verify the NAP on GBP, Yelp (extra-touch-cleaning-specialist-sandy), Facebook, BBB, Angi, Thumbtack, Nextdoor, Apple Maps and Bing Places. Use a domain email. (effort Medium, Off-Site Accounts)
**Verify:** Manually compare each profile's name, address and phone with the site

### [Low] No embedded map or location-page signals on site
The page markup has no Google Maps iframe embed, only a link to the maps place. A map would help only if the business has a public location. For a service-area business a service-area map or list suits better.

**Fix:** If a public shop, embed the map on the contact/about page; otherwise skip it and show the area list with real job photos. (effort Low, Codebase/CMS)
**Verify:** Search the DOM for a maps iframe

### [Info] GBP details not verifiable from this audit
Primary category, secondary categories, services, photos, posts, Q&A, review count and rating, and review velocity could not be checked. No ratings or counts are quoted.

**Fix:** Audit the GBP manually: primary category such as 'Carpet cleaning service' (TO CONFIRM best fit), secondary categories (air duct cleaning, water damage restoration, upholstery cleaning), services and photos, weekly posts, review replies. (effort Medium, Off-Site Accounts)
**Verify:** Open the GBP link and review the categories and reviews

## Notes
- Score left null: GBP, citations and review data could not be verified (no WebSearch, no DataForSEO, yelp.com unreachable).
- Business type: service-area business (hybrid if the address is a public shop, TO CONFIRM). Vertical: home services (carpet, vent and floor cleaning).
- Proximity is outside the site's control (about 55% of ranking variance per the Search Atlas study).
