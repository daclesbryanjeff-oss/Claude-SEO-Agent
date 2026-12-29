# Schema / Structured Data: riggscustom.com (2026-12-29)

**Score: 55/100** (judgement score, not a Google metric)

## Detected (server HTML, raw/pages/*.raw.html)

| Pages | JSON-LD types | Result |
|---|---|---|
| / | Organization, HomeAndConstructionBusiness, WebSite, WebPage, Review, FAQPage | Parses; Review ineligible |
| 6 /services/* | HomeAndConstructionBusiness, Service, WebPage, BreadcrumbList, Review, FAQPage | Parses; Review ineligible; 2 unresolved @id |
| 8 /locations/* | Organization, HomeAndConstructionBusiness | Parses; inconsistent with home |
| 8 others | none | Missing |

No Microdata or RDFa. No deprecated HowTo or SpecialAnnouncement.

| Block | Verdict |
|---|---|
| Business (LocalBusiness subtype) | name, address present; street, geo, priceRange absent |
| Organization | Valid; duplicates the business entity |
| BreadcrumbList | Pass; omits /services level |
| Service, WebPage, WebSite | Valid |
| Review | Fail (self-serving) |
| FAQPage | Valid, no rich result (Info) |

## What works

- JSON-LD format, https://schema.org context, absolute URLs; all blocks on 15 pages parse
- Server-rendered, so crawlers see markup without JavaScript
- Home has WebSite, WebPage and business nodes with phone, hours, 8 service cities
- Service pages have Service (provider, areaServed) and BreadcrumbList

## Findings

### [High] Self-serving Review markup on the business (home and 6 service pages)
- Evidence: A first-party 5/5 Review by 'Sarah & Mike T.' with itemReviewed #localbusiness is repeated on 7 pages (raw/pages/home.raw.html, services_*.raw.html), including flooring and painting, though it describes a kitchen. The quote is not the one shown for that name on /testimonials, and was not found in the rendered text of home or flooring (home reviews load in a blocked links.riggscustom.com iframe, so widget content is unverified). Google gives no review stars for self-serving LocalBusiness/Organization reviews, and markup must match visible content.
- Fix: Delete every Review/Rating node. Keep testimonials as visible HTML. Do not add aggregateRating. (effort: Low)
- Verify: No '"@type": "Review"' in any page source.

### [High] Schema pages canonicalise to the homepage
- Evidence: All 8 location pages carry JSON-LD but their server canonical is https://riggscustom.com/, as do /about, /contact, /gallery (raw_canonical in raw/crawl-summary.json). Page-level markup on a URL declared as a duplicate is likely to be disregarded.
- Fix: Self-canonicalise every page before deploying page schema (tracked under technical SEO). (effort: Low)
- Verify: Each page's rel=canonical equals its own URL.

### [Medium] Two entities for one business, redefined differently by template
- Evidence: Organization (#organization) and HomeAndConstructionBusiness (#localbusiness) describe the same company. Home: name with 'LLC', founder, address. 8 location pages: name without 'LLC', Organization has only contactPoint, business lacks areaServed and email.
- Fix: Use one GeneralContractor node with @id https://riggscustom.com/#organization on all pages (fixes/01); remove the old blocks and repoint provider/about/publisher references. (effort: Medium)
- Verify: Exactly one business node, identical on all pages.

### [Low] Unresolved @id references on the 6 service pages
- Evidence: WebPage.publisher points to #organization and isPartOf to #website, but neither node is defined on those pages.
- Fix: Emit fixes/01 site-wide so references resolve on each page. (effort: Low)
- Verify: Every @id reference has a definition on the same page.

### [Medium] 8 of 23 pages have no structured data
- Evidence: /about, /contact, /gallery, /testimonials, /locations, /services, /privacy-policy, /terms-and-conditions have zero JSON-LD, Microdata or RDFa.
- Fix: Deploy fixes/01 site-wide and fixes/03 on /about. Optionally ContactPage (/contact) and CollectionPage (/gallery, /locations, /services). No Review markup on /testimonials. None of these page types creates a rich result on its own. (effort: Medium)
- Verify: Each indexable page returns at least the business node.

### [Medium] Location pages lack page-level schema
- Evidence: All 8 carry only the generic business pair: no WebPage, Service with the city as areaServed, or BreadcrumbList.
- Fix: Apply fixes/02 (Chandler instance) per city, changing URL slug, city name and page title. (effort: Medium)
- Verify: Rich Results Test detects a breadcrumb on each location page.

### [Medium] sameAs omits Facebook and Instagram
- Evidence: sameAs lists only BBB, while facebook.com/RiggsCustomRenovations, instagram.com/riggscustomreno and a Google Maps link are linked on-site (crawl-summary external_links).
- Fix: Add Facebook and Instagram (without fbclid) to sameAs and the Maps link as hasMap (fixes/01). (effort: Low)
- Verify: sameAs holds three profile URLs.

### [Low] LocalBusiness address has no street; several recommended properties absent
- Evidence: PostalAddress has only Chandler, AZ, US; no streetAddress, postalCode, geo or priceRange. Google lists address as required, and a locality-only value may limit local business eligibility.
- Fix: Add street/postal code only if the business publishes a real staffed address. Otherwise keep locality and areaServed and manage the service area in Google Business Profile. (effort: Low)
- Verify: Rich Results Test on home shows no errors.

### [Low] Service breadcrumbs skip the /services level
- Evidence: BreadcrumbList on service pages is Home > Service; /services exists.
- Fix: Use Home > Services > <Service>. (effort: Low)
- Verify: Three ListItems on each service page.

### [Low] Logo and images hosted on a third-party CDN; logo file is oversized
- Evidence: logo and image are on vibe.filesafe.space. Third-party hosting is valid if crawlable (the logo returns 200). The logo is 4167x4167 and 952 KB, and is a different file from the header logo.
- Fix: Optionally serve a smaller logo from riggscustom.com at a stable URL; add 16:9 and 4:3 business images (current one is 3:4 only). (effort: Low)
- Verify: Logo URL returns 200 and is at least 112x112.

### [Info] FAQPage on home and 6 service pages
- Evidence: Valid JSON; questions are visible and answers appear on click (checked on home and flooring). Google retired FAQ rich results for all sites on 2026-05-07, so there is no SERP benefit.
- Fix: No action needed; keep answers in sync with the page, or remove. Any AI-search benefit is unconfirmed. (effort: Low)
- Verify: Answers match visible accordion text.

## Implementation

1. Fix canonicals.
2. Remove existing Organization, HomeAndConstructionBusiness, WebSite and Review blocks. On service pages keep Service, WebPage, BreadcrumbList and repoint #localbusiness references to #organization.
3. Paste fixes/01-organization-schema.jsonld site-wide.
4. Paste fixes/02-page-schema.jsonld on /locations/chandler; for other cities change slug, city name and title.
5. Paste fixes/06-about-page-schema.jsonld on /about.
6. Test with Rich Results Test and validator.schema.org (not run in this audit).

## TO CONFIRM

- Public email: info@riggscustom.com (visible text, JSON-LD) vs riggscustomrenovations@gmail.com (mailto href behind the header link on all 23 pages). Fix files use info@.
- Years of experience: '15+ Years' (home badge), construction since age 15 and 8 years of project management (home/about). Not marked up. The '18+' in terms is an SMS age requirement, not an experience claim.
- Founding year (no foundingDate emitted).
- Street address: none published. Confirm whether this is a service-area business that hides its address; do not invent one. No geo coordinates emitted.
- Google Maps short link maps.app.goo.gl/92hUmzPyTTKjybxw6 could not be resolved (host blocked). Confirm it opens the business's own profile (used as hasMap).
- BBB profile is under Tempe while the site states Chandler. Confirm the correct city.
- ROC #359112: shown on site, not checked against the Arizona ROC registry; licence class unknown (GeneralContractor type assumes general contracting).
- priceRange: not published.
- '5.0 Rating' and 'Hundreds of Projects' badges on home: unverified; no rating or count marked up.
- Testimonials' authenticity and permission. 'Sarah & Mike T.' has a different quote on /testimonials than in JSON-LD.
- Legal name and ASU degree are taken from site copy only.
