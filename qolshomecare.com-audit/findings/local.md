# Local SEO Findings: qolshomecare.com

**Score: 38/100** (provisional; off-site data unverified)

Business type: SAB (no street address). Vertical: non-medical senior home care (healthcare-adjacent).

## Dimension scores
- GBP Signals: 9/25
- Reviews & Reputation: 3/20
- Local On-Page SEO: 13/20
- NAP Consistency & Citations: 6/15
- Local Schema Markup: 4/10
- Local Link & Authority Signals: 3/10

## NAP audit
| Source | Name | Address | Phone |
|---|---|---|---|
| Visible HTML | QOLS Home Care / Quality Of Life Specialists, LLC | none (SAB) | (623) 806-0751 |
| tel: link | n/a | n/a | +16238060751 |
| JSON-LD | Quality Of Life Specialists, LLC | none | +1-623-806-0751 |
| WebSite schema | Quality Of Life Specialists Home Care | n/a | n/a |
| GBP / directories | not verified | not verified | not verified |

Phone consistent on-site; business name has 3 variants.

## What works
- Phone number is consistent: (623) 806-0751 visible 106 times, tel:+16238060751 link, and +1-623-806-0751 in JSON-LD on all pages sampled; no conflicting numbers for the business.
- Clear SAB framing: no street address displayed; city pages state map 'does not mark a QOLS office'; areaServed lists 9 cities in schema.
- Four dedicated city pages with unique title/H1 ('Home Care in {City}, AZ'), city FAQs, ZIPs on Surprise, cross-links between cities and to service pages.
- Dedicated service and specialty pages (8) with schema Offer catalog linking to them, a strong local organic factor.
- GBP review link (g.page/r/CcY5fCz8-cIFEBM/review) is present on the homepage, showing a GBP exists.
- Strong E-E-A-T supporting outbound links to AZ DES, Alzheimer's Association, AAA, and 'Since 2012' + founder names in schema.

## Findings
### [High] No LocalBusiness-type schema; only generic Organization
Every page emits one JSON-LD graph with @type Organization (@id #organization) plus WebPage. No LocalBusiness/HomeAndConstructionBusiness subtype, no geo, no openingHoursSpecification, no sameAs, no aggregateRating, no address/PostalAddress, no priceRange, no image. Schema.org has no dedicated senior-care type; LocalBusiness (optionally with additionalType) is the closest fit. Hours exist only in body text (Owner contact Mon-Thu 8-6).
- Recommendation: Change the sitewide node to LocalBusiness (optionally also Organization), keep @id, add areaServed (already present, but use AdministrativeArea/City with containedInPlace State AZ), openingHoursSpecification for Mon-Thu 08:00-18:00 (confirm with owner), sameAs (GBP, Yelp, BBB, Facebook etc. once confirmed), image, and a PostalAddress with only addressLocality/addressRegion/postalCode if the street address stays hidden. Only add aggregateRating if reviews are genuinely displayed on page.
- Effort: Low | Surface: Codebase/CMS
- Verify: Rich Results/Schema validator shows LocalBusiness with telephone, areaServed, openingHoursSpecification, sameAs.

### [High] Review signal on site is a bare link; no visible rating, count, or testimonials
Homepage footer has 'Share your experience on Google' linking g.page/r/CcY5fCz8-cIFEBM/review (the only g.page link in external_links). No on-page star rating, review count, testimonial text, or review widget found in raw HTML; no Review/aggregateRating schema. Actual GBP rating/count NOT verified (WebSearch unavailable; third-party hosts blocked).
- Recommendation: Add a testimonials section (real, consented reviews with first name + city) on home and city pages; link to the GBP profile (not only the write-review URL); consider an embedded GBP reviews feed. Do not mark up reviews of self-served content as aggregateRating unless policy-compliant.
- Effort: Medium | Surface: Codebase/CMS
- Verify: Page shows named reviews with source link; GBP profile URL present in sameAs.

### [High] GBP listing could not be verified; category, reviews, hours, service-area settings unknown
WebSearch tool was not available and Bing/Google/Yelp/BBB hosts are not resolvable from this sandbox. Only evidence of a GBP is the review short-link. Proximity/category data unobserved. No GBP website-link/UTM or maps-embed of the GBP place on site (location-page iframe is a generic query for the city, which the page itself says 'does not mark a QOLS office').
- Recommendation: Manually confirm in GBP: primary category (e.g., 'Home health care service' vs 'Senior citizen services'/'Non-medical home care' options available at time of check - TO CONFIRM), address hidden as SAB with service areas for Sun City, Sun City West, Surprise, Peoria, Goodyear, Avondale, Litchfield Park, Buckeye, Glendale, matching hours (Mon-Thu 8-6 vs listing), services list, posts, photos, Q&A. Add UTM to website link.
- Effort: Low | Surface: Off-Site Accounts
- Verify: Screenshot of GBP dashboard categories/service areas; hours match site.

### [Medium] Location pages are templated with high sentence overlap; doorway risk
4 city pages (sun-city 638w, surprise 493w, goodyear 487w, peoria 606w). Sentence-level overlap (sentences >30 chars) between pairs: Surprise/Goodyear 21 of 32 and 31 identical (~65-68%); Sun City vs others ~20 of ~32-47; Peoria vs others 17 of 32-42. Shared blocks: bullet list of services, 'How do we choose the right schedule?', 'What if I live elsewhere...' FAQ, hospital discharge FAQ, cost estimator copy ($37-$46/hr). Unique parts: ZIPs for Surprise (85374, 85379), city names, intros. Doorway swap test: Surprise page text would read nearly identically with 'Goodyear' substituted. Pages do link to each other and to services (good).
- Recommendation: Add genuinely local content per page: neighborhoods/communities served (e.g., Sun City Grand, Sun City West Anthem - verify), nearby hospitals/clinics (TO CONFIRM), local resources (senior centers, AAA contacts), local caregiver/client stories, drive-time or availability notes, distinct FAQs. Target under ~30% shared sentences. Remove cloned FAQ answers or vary them.
- Effort: Medium | Surface: Codebase/CMS
- Verify: Re-run sentence-overlap check; each city page has >=40% unique body text and city-specific entities.

### [Medium] areaServed lists 9 cities but only 4 have city pages
Schema/home service area lists Sun City West, Avondale, Litchfield Park, Buckeye, Glendale with no dedicated page; sitemap has only sun-city, surprise, goodyear, peoria. Sun City West is core to the senior-care market. 
- Recommendation: Add Sun City West first (same quality bar as above, not clones), then Glendale, Avondale, Buckeye, Litchfield Park only if unique content and real service capacity exist; otherwise trim areaServed to match. Also consider Youngtown/El Mirage/Anthem etc. - TO CONFIRM service coverage.
- Effort: Medium | Surface: Codebase/CMS
- Verify: New URLs in sitemap; internal links from locations hub/home/footer.

### [Medium] Citations (Yelp, BBB, Caring.com, A Place for Mom, Care.com, Home Care Association of AZ) not verified
Network policy blocks these hosts and WebSearch unavailable; no sameAs links or directory badges on site, so no on-page evidence of any citations. No outbound links to any of them in external_links.
- Recommendation: Manually search each directory and record NAP; claim/create profiles using exactly: Quality Of Life Specialists, LLC (dba QOLS Home Care - confirm legal/dba usage), phone +1-623-806-0751, same website URL, service areas. Prioritize BBB, Yelp, Caring.com, Care.com, Home Care Association of America/AZ chapter if member. Add profile URLs to sameAs.
- Effort: Medium | Surface: Off-Site Accounts
- Verify: Spreadsheet of directory URLs with NAP match; site: or direct-fetch check.

### [Medium] Business name inconsistency risk: legal name vs brand
Schema name: 'Quality Of Life Specialists, LLC'; WebSite name 'Quality Of Life Specialists Home Care'; title suffix and header 'QOLS Home Care'. GBP name unverified. Three name forms across sources.
- Recommendation: Choose one primary public name that matches GBP and signage/real-world use (e.g., 'QOLS Home Care'), set Organization name accordingly with legalName and alternateName for the others.
- Effort: Low | Surface: Codebase/CMS
- Verify: Name identical in schema, title, footer, GBP, directories.

### [Medium] Arizona licensing/credential trust signals absent; licensing requirement unverified
Searched all 29 pages: 'licensed' appears only in contexts referring to other licensed providers; no state license number, no ADHS reference. Page claims: 'background-checked, trained & bonded', 'insured and bonded', since 2012. Whether Arizona requires an ADHS license for non-medical companion/homemaker/personal care agencies could NOT be verified (ADHS host unreachable, WebSearch unavailable). Do not assert either way. Arizona's home health/home care licensing categories are governed by ADHS; owner should confirm which applies to them.
- Recommendation: Owner/legal to confirm with ADHS whether a license (e.g., 'home care agency'/'home health agency' categories) applies to their services; if a license exists, display license number and verification link in footer/About; add BBB/association badges and insurance proof as evidence. Mark all as TO CONFIRM until documented.
- Effort: Low | Surface: Off-Site Accounts
- Verify: License number (if applicable) appears in footer and matches ADHS public facility search.

### [Low] No locations hub / city pages not in main navigation context
No /locations/ index in the 29 sitemap URLs (only four child pages). Hub would support crawl depth and list all service areas.
- Recommendation: Create /locations/ hub linking all city pages with unique summary per city.
- Effort: Low | Surface: Codebase/CMS
- Verify: /locations/ returns 200 and is in sitemap.

### [Low] No street address / SAB handling is appropriate but not stated; contact surface thin
Phone appears 106 times in the same format (623) 806-0751, tel:+16238060751 on home, schema +1-623-806-0751: consistent. No street address or PostalAddress anywhere; schema email qolsaz@gmail.com not shown in visible text (mailto links none). Contact is form + phone. Hours only in homepage sidebar.
- Recommendation: Keep address hidden if SAB, but add visible hours and a clear 'we come to you; serving...' statement on a Contact/footer; consider a dedicated contact page with form (get-care-now exists). Use a domain email if possible.
- Effort: Low | Surface: Codebase/CMS
- Verify: Footer shows name, phone, service-area statement, hours.

### [Info] Map embeds are generic city maps, not a GBP place; no GBP-linked directions
Only /locations/surprise/ (and likely other city pages) include an iframe to google.com/maps?q=Surprise%2C%20AZ; the page explicitly says it does not mark an office. Appropriate for an SAB hiding address, but provides no GBP/entity signal.
- Recommendation: Optionally embed/link the GBP profile (share URL) instead, or drop iframes to reduce third-party load.
- Effort: Low | Surface: Codebase/CMS
- Verify: Embed or link resolves to the QOLS GBP.

## Notes
- Business type: service-area business (SAB). Industry: healthcare-adjacent non-medical home care (senior care). Proximity (about 55% of ranking variance per Search Atlas) is outside site control.
- seo-maps was not run (no DataForSEO). WebSearch tool was not available in this subagent and Bing/Yelp/BBB/ADHS hosts are not resolvable, so GBP rating/count/category, citations, and AZ licensing rules were NOT verified. Scores for GBP, reviews, and citations reflect on-page evidence only and are provisional.
- Review velocity, response rate, and rating not observed.
