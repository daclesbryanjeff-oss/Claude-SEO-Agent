# Schema / Structured Data: 68/100

Source: raw/pages/*.raw.html (prerendered), compared with rendered DOM. Google Rich Results Test was not run.

## Detected and validation

| Pages | Types | Result |
|---|---|---|
| Home | Electrician, Organization, BreadcrumbList | Parses; duplicate entity; 1-item breadcrumb |
| 9 city | Electrician, Organization, BreadcrumbList | Fail: breadcrumb level 2 is a 404 page |
| 10 core service | Electrician, Service, BreadcrumbList | Warn: self-repeating breadcrumb, dangling #organization |
| Same-day | Electrician, Service (Offer $189), BreadcrumbList | Warn: dangling #organization |
| 2 posts | Electrician, BlogPosting, FAQPage, BreadcrumbList | Warn: no dates/image |
| Blog index | Electrician, Blog, BreadcrumbList | Warn: dangling #organization |
| Contact | ContactPage (unlinked Electrician), BreadcrumbList | Warn |
| About, AI Info, Privacy, Terms | BreadcrumbList | Warn: relative URLs |
| Our Work | BreadcrumbList | Pass |

## What works

- Valid JSON-LD on 30 of 30 sitemap pages with https://schema.org context
- Electrician subtype with stable #business @id, consistent NAP, hours and ROC identifier
- 11 Service nodes, each with unique @id and provider -> #business, resolved on the same page
- FAQ markup matches visible text exactly
- No self-serving review or rating markup

## Findings

### [High] City page breadcrumbs point to a 404 page served with HTTP 200
All 9 city pages list position 2 'Service Areas' -> https://fourwallselectric.com/service-areas/. That URL returns 200, H1 '404', title of the homepage, canonical '/', 49 raw words, no JSON-LD (crawl-summary.json). It is not in sitemap.xml.
Fix (Medium): Build a real /service-areas/ hub (preferred) or remove level 2 so the trail is Home > City.
Verify: curl /service-areas/ returns a real hub page, or city BreadcrumbList has 2 items.

### [Medium] Business declared twice, and parentOrganization makes it its own parent
Electrician #business appears on 24 pages with parentOrganization -> #organization, an Organization with the same name, phone, address and sameAs. #organization is defined on only 10 pages (home + 9 city), so the reference is undefined on the other 14 (11 service pages, /blog/, 2 posts).
Fix (Low): Use one Electrician node (#business). Delete the Organization node and parentOrganization; move contactPoint onto #business (fixes/01-organization-schema.jsonld).
Verify: No page contains #organization or parentOrganization.

### [Medium] Service page breadcrumbs repeat the page URL as a fake parent
10 service pages: position 2 'Electrical Services' and position 3 both link to the current page (e.g. /electrical-panel-upgrades/). No services hub exists at that level. /same-day-electrical-service/ correctly uses 2 levels.
Fix (Low): Use Home > Service name, or create a services hub and point level 2 to it.
Verify: No BreadcrumbList repeats an item URL.

### [Medium] BlogPosting has no datePublished, dateModified or image
Both posts carry headline, author, publisher, url only of the Article properties; no publish date was found in prerendered or rendered HTML. None are strictly required by Google, but all three are recommended.
Fix (Low): Add the real publish and modified dates (show them on the page) and a post image. Do not use the sitemap lastmod (2026-09-17 on every URL) as a publish date without confirming.
Verify: Rich Results Test on both posts shows dates and image.

### [Low] Blog author and publisher are unlinked, anonymous Organization nodes
author/publisher = {Organization, name 'Four Walls Electric'} with no @id, a third copy of the business.
Fix (Low): Set publisher to {"@id": "https://fourwallselectric.com/#business"}. For author, use the Person who actually wrote the post (Jason Walls only if confirmed), otherwise the same #business reference.
Verify: Posts reference #business; #business node present on the page.

### [Low] Relative breadcrumb URLs on About, AI Info, Privacy and Terms
item values are '/' and '/about/', '/ai-info/', '/privacy-policy/', '/terms-and-conditions/'.
Fix (Low): Emit absolute https URLs.
Verify: grep '"item":"/' returns nothing.

### [Low] About, Our Work and Contact do not connect to the business entity
About and Our Work have BreadcrumbList only. Contact's ContactPage.mainEntity is a second Electrician without @id, url or hours. About names the owner (Jason Walls) with a photo, but no Person markup exists on any page.
Fix (Low): Add AboutPage + Person (fixes/03 plus fixes/01). Set ContactPage.mainEntity to {"@id": ".../#business"} and include the #business node on that page. Our Work: CollectionPage is optional and has no Google rich result.
Verify: About page graph resolves #business and #jason-walls.

### [Low] City pages carry no page-specific entity
The 9 city pages ship exactly the homepage graph (same Electrician and Organization); only the breadcrumb differs.
Fix (Low): Add WebPage + Service with areaServed set to that city (fixes/02-page-schema.jsonld is the Peoria example). This clarifies meaning only; it does not fix the near-duplicate copy.
Verify: Each city page has one Service with a matching areaServed.

### [Low] Offer catalog omits two services and does not link to service pages
hasOfferCatalog lists 9 services by name only; Real Estate Electrical Repairs and Same-Day Electrical Service (both have Service nodes) are missing.
Fix (Low): Use the 11-item catalog with @id and url in fixes/01.
Verify: Each catalog @id matches a service page #service @id.

### [Low] Home BreadcrumbList has a single item
Home graph has only position 1 'Home'. Google requires at least two ListItems for breadcrumb eligibility.
Fix (Low): Remove it from the homepage.
Verify: Home JSON-LD has no BreadcrumbList.

### [Low] Same-day $189 Offer can read as the price of the whole service
Service.offers price 189 USD; the description says it is the Service Call & Diagnostic fee.
Fix (Low): Add name "Service Call & Diagnostic" to the Offer so the fee is not read as a job price.
Verify: Offer has that name.

### [Info] FAQPage on the two blog posts has no Google rich result
11 Q&A (5 + 6); every question and answer matches visible text. Google retired FAQ rich results on 2026-05-07.
Fix (Low): No action needed; keep only while it matches the page. Do not add more for SERP purposes.
Verify: Question text still matches the page after edits.

### [Info] No self-serving rating or review markup (correct)
No aggregateRating or Review in any block, despite visible '5.0 Google Rating', '5-star rated on Google' and named testimonials.
Fix (Low): Do not add them: reviews of your own LocalBusiness on your own site are not eligible for review stars.
Verify: grep aggregateRating returns nothing.

### [Info] Address has no street and no priceRange; keep it that way unless confirmed
address has locality, region, postalCode 85310, country on all copies. Service-area business, no street shown anywhere. Google's LocalBusiness lists address as required, so the Rich Results Test may warn on streetAddress. priceRange is absent (recommended, not required).
Fix (Low): Do not invent or publish a home address. Add priceRange only if the owner picks a value.
Verify: Owner decision recorded.

### [Low] Truck photo may show a misspelled domain
Image adecf094-bbd0-4ded-adda-2dd6e8ca767e.png (alt 'Jason Walls with Four Walls Electric truck'): the door sign appears to read FOURWALLSLECTRIC.COM. Low resolution; could be the physical magnet or image editing. No GPS EXIF. Not used in the fix files.
Fix (Low): Owner to check the original photo and the magnet; replace if wrong.
Verify: Zoomed image shows fourwallselectric.com.

## Notes and TO CONFIRM

- TO CONFIRM: streetAddress and geo (not shown; do not add for a service-area business unless the owner wants it public)
- TO CONFIRM: priceRange
- TO CONFIRM: BlogPosting datePublished/dateModified, post images and human author
- TO CONFIRM: Which Google Business Profile the share.google/irUPjsYdrE3FLVvr5 link resolves to (not fetchable here); replace with the stable Maps CID URL once confirmed
- TO CONFIRM: Ownership of the Facebook and Instagram profiles (linked from the site; not fetched)
- TO CONFIRM: ROC #359404 status at the Arizona ROC (only the site claim was checked)
- TO CONFIRM: Jason Walls is treated as founder based on About text; confirm
- TO CONFIRM: The owner photo used as image in fixes/01 is a genuine, unedited photo
- TO CONFIRM: foundingDate (none published; "8+ Years Exp." is the owner's experience, not company age)
- Syntax: every prerendered block parses; 0 Microdata, 0 RDFa; rendered DOM JSON-LD equals prerendered on every page with a saved rendered copy. The browser shell (raw/shell.html) has no JSON-LD until it renders.
- NAP, hours and licence are identical across all blocks and match visible text/llms.txt.
- fixes/01 goes on every page that references #business, replacing the current Electrician and Organization nodes. fixes/02 (Peoria example) and fixes/03 (About) each replace that page's BreadcrumbList. The About example is a separate file (03) so no file mixes two pages.
- The Person node in fixes/01 describes the owner shown on the About page and homepage.
- No ratings, review counts, prices, founding date or priceRange are in the fix files.
