# Schema / Structured Data (score 48/100)

## Detected
- Home: WebSite + HomeAndConstructionBusiness (2 JSON-LD blocks). Other 4 pages and 404: none.

## Findings
- **[Medium] Homepage business node uses non-standard @context and weak @id**: Business JSON-LD uses @context {"@vocab":"http://schema.org/"} (http, not https://schema.org) and @id equals bare URL https://www.extratouchcleaningspecialist.com (no fragment, collides with the WebSite/page URL). The WebSite and business nodes are separate unlinked blocks. Fix: Replace with the @graph in fixes/01-organization-schema.jsonld (https context, #business/#website ids, publisher link).
- **[Medium] Telephone not E.164**: telephone is "8016749509" (home.raw.html JSON-LD). Fix: Use "+18016749509".
- **[Low] Type choice: HomeAndConstructionBusiness**: schema.org has no cleaning-specific LocalBusiness subtype; HomeAndConstructionBusiness is valid but generic. Fix: Use LocalBusiness (as in fix 01) and describe services via Service nodes.
- **[Medium] Logo hosted on third-party S3 (housecall-attachments)**: logo URL is on housecall-attachments-production.s3.us-west-1.amazonaws.com, a host the business does not control; may change/break, 2020-era file (image_1587088350). Fix: Upload logo to the Duda site (irp.cdn-website.com or own domain) and update logo URL. Fix file keeps the existing URL until then.
- **[Medium] Missing areaServed, sameAs, image, priceRange**: None present in homepage JSON-LD although homepage lists 12 served areas and links Facebook, Yelp, Google Maps. Fix: areaServed and sameAs added in fix 01. image and priceRange omitted: no verified value (TO CONFIRM).
- **[Medium] No Service or BreadcrumbList on service pages**: jsonld arrays empty for /carpet-cleaning, /floor-and-vent-cleaning, /about-us, /reviews (crawl-summary.json; 0 ld+json in raw HTML). Fix: Add Service + BreadcrumbList from fixes/02-page-schema.jsonld (split per page; each page should carry its own breadcrumb/service).
- **[Info] Review/AggregateRating: correctly absent, do not add**: /reviews page has no review markup. Self-serving LocalBusiness/Organization review markup is not eligible for Google review stars. Fix: Do not mark up on-site testimonials as Review/AggregateRating on the business entity. Rating figures are not verified and are not included.
- **[Low] Missing Duda-generated hours check / sparse description**: Hours Mon-Fri 10:00-16:00 only; no description/image on business node. Fix: Description added in fix 01 (derived from site copy). Add image URL once a business photo URL on own CDN is confirmed (TO CONFIRM).

## TO CONFIRM
- priceRange
- image
- aggregateRating
- foundingDate
- sameAs ownership

## Fix files
- fixes/01-organization-schema.jsonld (graph; deploy on homepage)
- fixes/02-page-schema.jsonld (split Service+Breadcrumb per page)
