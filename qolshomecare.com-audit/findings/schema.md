# Schema / Structured Data (score 62/100)

## Detected
- 29/29 pages: 1 JSON-LD block each, valid JSON, https context. Organization (#organization, with 8-item OfferCatalog) on service/specialty pages and home; WebPage on all others; Service on 8 service/specialty pages. No BreadcrumbList, Article, Person node, LocalBusiness, FAQPage, Review.

## What works
- All 29 pages have exactly 1 valid, parsable JSON-LD block with https://schema.org context
- Stable @id graph: #organization, #webpage, {url}#service; Service.provider resolves to #organization
- Service schema on all 8 service/specialty pages; WebPage with about->Organization elsewhere
- Absolute URLs, no deprecated types (no HowTo/FAQPage/SpecialAnnouncement), no fake reviews or ratings
- Org data matches visible site (phone 623-806-0751, founded July 2012, founders, cities)

## Findings
### [Medium] No BreadcrumbList on any of 29 pages
crawl-summary.json: every page has 1 JSON-LD block; none contains BreadcrumbList. No /services/ hub exists in sitemap-urls.txt.
- Fix: Add BreadcrumbList per page (template fixes/02, 03). Last crumb may omit item; skip a 'Services' crumb unless a hub URL exists.
- Effort: Low | Surface: Codebase/CMS | Verify: Rich Results Test shows BreadcrumbList detected on a service and a resource page.

### [Medium] Organization is not a LocalBusiness subtype and has no address/geo/sameAs
All 29 pages embed Organization (@id #organization) with no @type LocalBusiness, address, geo, sameAs, image, openingHours. Business is a non-medical service-area business.
- Fix: Use ['LocalBusiness','ProfessionalService'] (avoid MedicalBusiness/Hospital-type markup: QOLS is non-medical). Keep the same @id. Add address only if publicly shown (TO CONFIRM; SAB may hide it), plus sameAs for GBP/Facebook/LinkedIn (TO CONFIRM). See fixes/01.
- Effort: Low | Surface: Codebase/CMS | Verify: Validator shows LocalBusiness with same @id on all pages; @id graph resolves.

### [Medium] Founders marked up as bare Person with no @id; no Person nodes on Meet the Team
Organization.founder has 2 Persons (name only, no @id/jobTitle). /about/meet-the-team/ visibly lists titles (Co-Owner & CFO; Co-Owner & COO) but its JSON-LD is only WebPage+Organization.
- Fix: Define Person nodes with @id, jobTitle, worksFor on the team page and reference them from founder (fixes/01). Add sameAs (LinkedIn) only if confirmed.
- Effort: Low | Surface: Codebase/CMS | Verify: Team page JSON-LD contains two Person nodes referenced by Organization.founder.

### [Medium] Resource guides (7) use generic WebPage, no Article
/resources/* guides: type WebPage only; no author, datePublished, dateModified. No visible dates found (0 <time> elements on when-to-start).
- Fix: Mark guides as Article (fixes/03) with author/publisher. Add datePublished/dateModified only once true dates are confirmed and shown on page (TO CONFIRM).
- Effort: Low | Surface: Codebase/CMS | Verify: Article node present on each guide; dates match visible dates.

### [Low] Service nodes lack serviceType, image, offers context; areaServed uses 'City' with 'Sun City, Arizona' as name
9 Service pages (4 services, 4 specialty): areaServed items like {City,'Sun City, Arizona'}; no serviceType. Cities should be name 'Sun City' with containedInPlace State.
- Fix: Use clean city names + containedInPlace and add serviceType (fixes/02). Do not add price: cost page states $37-$46/hr but pricing varies; TO CONFIRM before Offer.
- Effort: Low | Surface: Codebase/CMS | Verify: Service node validates with serviceType and clean areaServed.

### [Low] Inline WebSite object lacks @id and per-page graph duplicates Organization
Every page isPartOf {WebSite} inline without @id; the full Organization (incl. 8-item OfferCatalog) is repeated on all 29 pages (~3.3-3.6 KB JSON-LD each).
- Fix: Define WebSite once with @id #website and reference by @id; keep full Organization on home/about only, reference {'@id'} elsewhere (optional).
- Effort: Low | Surface: Codebase/CMS | Verify: isPartOf resolves to #website; page JSON-LD size reduced.

### [Low] Location pages (Sun City, Surprise, Goodyear, Peoria) have WebPage only
4 /locations/* pages: WebPage with about=Organization; no place-specific markup.
- Fix: Add areaServed City-specific Service or WebPage.about Place; no fake address. Keep simple.
- Effort: Low | Surface: Codebase/CMS | Verify: Location JSON-LD references the city with containedInPlace.

### [Info] FAQ page has no FAQPage markup (correct)
/faq/ is WebPage only. FAQPage rich results are retired for all sites (May 7, 2026); no SERP benefit.
- Fix: Do not add FAQPage for Google. If visitor Q&A is real use QAPage; otherwise leave as is.
- Effort: Low | Surface: Codebase/CMS | Verify: No FAQPage added.

### [Info] Unverified facts withheld from fix files
Not shown on site or not confirmed: street address, geo, sameAs profiles, aggregateRating/review (site only links g.page/r/CcY5fCz8-cIFEBM/review, a review-request link, not rating data), license numbers, article dates, price.
- Fix: Supply from owner, then add. Never mark up ratings without visible, genuine review data.
- Effort: Low | Surface: Off-Site Accounts | Verify: Owner confirms each TO CONFIRM item.

## TO CONFIRM (omitted from .jsonld)
- address (street, locality, postalCode)
- geo
- sameAs (Google Business Profile, Facebook, LinkedIn)
- aggregateRating/review
- datePublished/dateModified for 7 guides
- price/priceRange (site mentions $37-$46/hr; confirm before Offer)
- openingHours for business (site only states owner contact Mon-Thu 8am-6pm; used as ContactPoint.hoursAvailable)
- Person.sameAs/image for founders
- hasMap/GBP URL

## Implementation
- Type choice: LocalBusiness+ProfessionalService (non-medical; avoid medical types).
- fixes/01 (site-wide graph), fixes/02 (Service+Breadcrumb template; companionship example), fixes/03 (Article+Breadcrumb template).
- Note: the site uses Organization JSON-LD on 29 pages; fixes use the same @id so nothing breaks.
