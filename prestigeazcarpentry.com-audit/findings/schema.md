# Schema / Structured Data findings (score 38/100)

## Detected
- 18/24 pages have a single JSON-LD block (@context https://schema.org). None on /about, /OurProjects, /contact, /FrequentlyAskedQuestions, /privacy, /terms.
- Types: LocalBusiness (most), HomeAndConstructionBusiness (/MaranaAZ, /RioRicOAZ), Organization duplicates, Service (service pages), Review x3 + AggregateRating (5.0, 3 reviews). No BreadcrumbList, Person page, FAQPage, or WebSite.

## Findings
- **[High] Self-serving Review/AggregateRating markup on LocalBusiness**: Site-authored reviews (3 testimonials, ratingValue 5, reviewCount 3) are marked up as review/aggregateRating on the business itself on /, /home, /CustomHomeFraming, /commercialframing, /renovation, /Renovation, /VailAZ, /RioRicOAZ, /MaranaAZ, /GreenValleyAZ. Google does not show review stars for self-serving LocalBusiness/Organization reviews and may treat it as a spam/manual-action risk. Reviews are duplicated as top-level Review nodes on the homepage. Fix: Remove review, aggregateRating and standalone Review nodes from all JSON-LD. Keep testimonials as visible page content only.
- **[High] Review text names a different company ('Do It All Contracting')**: Review by 'Allen P.' says 'We had Do It All Contracting complete a bathroom remodel' yet is marked as reviewing Prestige Carpentry; a third review says 'Jerry made it smooth' while the owner is Albert. Mismatched, possibly misattributed content in structured data and on page. Fix: Confirm with the owner whether these are genuine Prestige reviews; correct or remove the text on-page and in markup.
- **[Medium] Inconsistent/incorrect LocalBusiness type**: Generic LocalBusiness used on most pages; HomeAndConstructionBusiness on /MaranaAZ and /RioRicOAZ; /TubacAZ and /CustomHomeFraming differ again. Several pages emit both LocalBusiness and a separate Organization duplicating the same entity. Fix: Use one GeneralContractor entity (fixes/01-organization-schema.jsonld) site-wide; drop the duplicate Organization nodes.
- **[Medium] Missing or relative/fragment-only @id; entities not linked**: Homepage, /about-less pages, city pages /TucsonAZ /NogalesAZ /Sahuarita etc. have no @id. Where present, ids are bare fragments (#localbusiness, #prestige-carpentry, #prestige-org, #organization) that differ per page, so the entity graph does not resolve to one entity. Service providers on /homeadditions are inline copies. Fix: Use absolute @id https://prestigeazcarpentry.com/#organization everywhere and reference it from Service.provider.
- **[Medium] Inconsistent telephone formats and a second phone number**: Schema uses +1-520-675-5151, (520) 675 5151 and +15206755151 across pages. Homepage visible tel link is (520) 445-5824, which appears in no schema. Fix: Standardise on E.164 (+1-520-675-5151) in schema; confirm which number is primary and make on-page, GBP and schema match.
- **[Low] Logo hosted on storage.googleapis.com**: logo = https://storage.googleapis.com/msgsndr/.../68c02a057cf8d6b9057abd86.png (GoHighLevel bucket path), separate from the assets.cdn.filesafe.space images. Not a stable brand-owned URL. Fix: Re-upload the logo to the site's media library/filesafe CDN (or own domain), at least 112x112 px, and update logo. Fix file retains the current URL until replaced.
- **[Medium] areaServed is a flat string list including 'Phoenix Valley' and 'Arizona'**: areaServed is ['Tucson','Vail',...,'Phoenix Valley','Arizona'] (plain strings, mixed granularity). Also repeated identically on every city page rather than being page-specific. Fix: Use City/Place objects (see fix 01); on each city page, set the Service areaServed to that city only.
- **[Medium] Unlinked or missing ID: ROC licence number conflict on homepage**: Homepage raw HTML contains both 'ROC 362618' (most occurrences, as in audit context) and 'ROC 262618' (4 occurrences in visible text). No credential in schema. Fix: Verify the licence against the AZ ROC lookup, fix the incorrect on-page occurrence, then add hasCredential. Omitted from fix files.
- **[Medium] No JSON-LD on 6 pages**: /about, /OurProjects, /contact, /FrequentlyAskedQuestions, /privacy, /terms have no JSON-LD. Fix: Add WebPage-level nodes: AboutPage (+ Person Albert Silvain, included in fix 01) on /about, ContactPage on /contact; BreadcrumbList on all inner pages. privacy/terms need nothing beyond BreadcrumbList.
- **[Medium] No BreadcrumbList anywhere; Service markup inconsistent**: No page emits BreadcrumbList. Service nodes exist only on /CustomHomeFraming (4 Services, bare-fragment ids), /commercialframing, /renovation, /Renovation, /homeadditions, /HomeAdditions (provider inlined, placeholder-like descriptions such as "as listed on the page's Services section"). City pages have no Service. Fix: Apply template in fixes/02-page-schema.jsonld to each service and city page; replace placeholder descriptions with real page copy.
- **[Medium] Markup emitted on duplicate/canonical-looped URLs**: Case-duplicate URLs (/Renovation vs /renovation, /HomeAdditions vs /homeadditions, / vs /home) carry identical JSON-LD; canonicals mostly point to /contact (see audit context), so schema URLs and breadcrumb items conflict with canonical targets. Fix: Fix canonicals first; use only canonical URLs in schema url/item fields.
- **[Low] Inconsistent value types and a stray url on city pages**: ratingValue is string '5' on /VailAZ but number elsewhere; /VailAZ url is https://prestigeazcarpentry.com (no trailing slash, not page URL); /homeadditions JSON-LD is 24.9 KB (largest, inline duplicated provider). Fix: Resolved by removing ratings and consolidating to the shared graph.
- **[Info] No FAQPage markup (informational)**: /FrequentlyAskedQuestions has no JSON-LD; its H2s are only Testimonials and CTA, so the page has little Q&A structure in headings. FAQ rich results were retired for all sites 2026-05-07. Fix: Do not add FAQPage for Google SERP benefit. Optional only if accepting unconfirmed AI/GEO value. No QAPage (no user-submitted Q&A).
- **[Low] No sameAs beyond Facebook; Person for owner absent from most pages**: Only external profile found on site: https://www.facebook.com/profile.php?id=61586205973539 (plus Google Maps short link maps.app.goo.gl/SUv18etJPYNdkVje8). Owner Albert Silvain only appears as a founder name string on pages with Organization. Fix: Link Person node via founder (fix 01). Add GBP/Yelp/BBB sameAs only after confirming they exist.

## TO CONFIRM (omitted from fixes)
- ROC licence number: 362618 vs 262618 conflict on homepage; hasCredential omitted
- Primary phone: +1-520-675-5151 (schema, used in fixes) vs (520) 445-5824 (homepage tel link)
- Owner job title (e.g. Owner/Founder) and Person sameAs profiles
- Founding date / '30+ years' claim (foundingDate omitted)
- Saturday/Sunday closed is stated on page; Mon-Fri 06:00-18:00 used from schema and page text
- Whether 'Arizona' statewide service area should be declared (omitted)
- Geo coordinates, priceRange, paymentAccepted (not found; omitted)
- Licensed/bonded/insured and insurance details (omitted)
- Review authenticity (Do It All Contracting mismatch); reviews not marked up
- Logo permanence/size of storage.googleapis.com image
- Service descriptions in fix 02 omitted pending real page copy
- Facebook URL is a profile.php?id= numeric page: confirm it is the business page

## Fixes
- fixes/01-organization-schema.jsonld
- fixes/02-page-schema.jsonld (array of two JSON-LD docs; paste each into its own script tag)
