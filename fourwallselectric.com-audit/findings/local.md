# Local SEO: 52/100 (provisional)

Business type: service-area business (no street address; map embeds labelled by city). Industry: home services, residential electrician.

| Dimension | Score |
|---|---|
| GBP Signals (25%) | 40 |
| Reviews & Reputation (20%) | 50 |
| Local On-Page (20%) | 58 |
| NAP & Citations (15%) | 70 |
| Local Schema (10%) | 72 |
| Local Links & Authority (10%) | 25 |

## NAP

| Source | Name | Phone | Address |
|---|---|---|---|
| Schema (home) | Four Walls Electric LLC | +16026539173 | Glendale, AZ 85310 (no street) |
| Contact page | Four Walls Electric | (602) 653-9173 | service radius from 85310 |
| llms.txt | Four Walls Electric LLC | (602) 653-9173 | Glendale, AZ 85310 |
| GBP, Yelp, BBB, Angi, Nextdoor, Housecall Pro, ROC | not verified | not verified | not verified |

No on-site discrepancies found.

## Reviews

Claimed 5.0 Google rating; count, velocity and response rate unknown. 35 testimonials on site.

## GBP checklist

Detected: share.google profile link, testimonials labelled Google Reviews, map iframe, project photos. Not detected: review link, profile-specific map, GBP posts. Unverified: category, hours, service area, photos on profile.

## What works

- Phone (602) 653-9173 is the only phone found on the prerendered pages; name, email and ROC number are consistent in HTML, schema and llms.txt
- Electrician subtype with telephone, hours, address locality/region/postcode and ROC identifier
- ROC #359404 (CR-11) shown prominently
- Service-area model is clear: 9 named cities, about 30 miles from 85310, trip charges stated
- 11 dedicated service pages including same-day; city pages linked site-wide
- Transparent $189 diagnostic fee and 2-year workmanship warranty
- Detailed customer testimonials; no self-serving rating markup
- Carefree page shows how localised copy can be done

## Prioritised actions

### 1. [High] Google Business Profile and citations could not be verified
Evidence: The only Google signal is https://share.google/irUPjsYdrE3FLVvr5 (schema sameAs, on-site link). share.google, Yelp, BBB, Bing and DuckDuckGo did not resolve in this sandbox and WebSearch was not available to this agent. Category, service area, hours, review count, rating and listing NAP are unknown. This is not evidence that listings are missing.
Fix: Owner to check the profile: primary category Electrician; only relevant secondary categories; service-area business with address hidden; phone (602) 653-9173; hours Mon-Fri 7-17; website link; services list; real job photos. Then search and claim Yelp, BBB, Angi, Nextdoor, Bing Places, Apple Business Connect and check the ROC record for matching name and phone. Allow those hosts in the session network settings to re-run the citation check. (effort Medium; Off-Site Accounts)
Verify: Each listing shows the same name and phone; GBP dashboard shows Verified.

### 2. [High] City pages are mostly one template (doorway risk)
Evidence: 9 city pages, main content with nav/footer and the testimonial block removed: 857-1,055 words, of which lines not found on any other city page (city name normalised) are 6% (North Phoenix), 10% (Peoria, Surprise), 12% (Scottsdale, Cave Creek), 15% (Phoenix), 19% (Sun City), 34% (Glendale), 41% (Carefree). Each also carries the same 1,240-word testimonial block. None shows a city-tied project or photo caption. Carefree is the best model (lot types, casitas, trip-charge note).
Fix: Rewrite each page with verifiable local proof: real jobs in that city with photos, reviews from customers there (only if the city is known), permit office and utility (TO CONFIRM per address), housing stock facts, travel/trip-charge terms. Start with Glendale, Peoria, North Phoenix. Consolidate or hold pages for cities with no real work to show. (effort High; Codebase/CMS)
Verify: Swap the city name between two pages; the text should no longer read correctly.

### 3. [High] Same 35 testimonials repeated on 24 pages, without date, source link or count
Evidence: home.raw.html has 35 'Verified Customer' testimonials under 'Google Reviews'; the full block is on 24 of the prerendered pages, including all 9 city and 10 core service pages. No dates, no link to the source review, no explanation of 'Verified'. '5.0 Google Rating' has no review count. Their match to the Google profile was not verified.
Fix: Show a few relevant, verbatim reviews per page, each with date and a link to the Google profile; put the full set on one page. Show the count beside 5.0 (TO CONFIRM). Drop 'Verified Customer' unless there is a real verification step. (effort Medium; Codebase/CMS)
Verify: Compare every quoted review with the Google profile; block appears in full on one URL only.

### 4. [Medium] No review request or review-reading path on the site
Evidence: No writereview, g.page or Google Maps profile link found in rendered pages; only the share.google social link. Review velocity and owner-response rate are unknown.
Fix: Add the GBP review link to invoices and post-job texts (Housecall Pro follow-up, TO CONFIRM feature in use). Ask every customer, without filtering by sentiment or offering incentives. Aim for a steady weekly cadence and reply to every review. Do not solicit Yelp reviews (against Yelp policy). (effort Low; Off-Site Accounts)
Verify: New Google reviews appear monthly and each has a reply.

### 5. [Medium] Map embeds appear hand-built and show no business profile
Evidence: All map iframes (home, about, 9 city pages in rendered DOM) use identical coordinates, the same id 0x872b4e6e3b4a4b4b:0x0 and timestamp 1700000000000; only the place label changes. This pattern looks placeholder, not a Google-generated share embed. Rendering not verified (google.com blocked). Maps are absent from prerendered HTML.
Fix: Replace with the embed copied from Google Maps for the business profile (service-area view), and check each map renders. (effort Low; Codebase/CMS)
Verify: Map loads and shows Four Walls Electric, not a blank or generic area.

### 6. [Medium] 'View All Service Areas' links to a 404 page that returns 200
Evidence: /service-areas/ serves '404 Oops! Page not found' (service-areas.raw.html) with HTTP 200, homepage title and canonical to /. Linked from contact and service pages. Not in sitemap.
Fix: Build a real service-area hub listing the 9 cities, the approx. 30-mile radius from 85310 and trip-charge terms; return real 404 for unknown URLs. (effort Low; Codebase/CMS)
Verify: curl -I of a random URL returns 404; /service-areas/ returns the hub with its own title.

### 7. [Medium] Urgency and 'free' wording conflicts with stated terms
Evidence: Same-day page H1 is 'Electrical Problem? We Fix It Today.' while other copy says same-day or next-day 'based on availability' and /ai-info/ says not to claim guaranteed same-day. 'GET A FREE QUOTE' and process step 'Free Consultation' sit beside a $189 Service Call & Diagnostic. Hours are Mon-Fri 7-17 with no statement about after-hours calls.
Fix: Use 'Same-day or next-day service when available'. State what is free (e.g. project estimates, TO CONFIRM) versus the $189 diagnostic visit. State the after-hours/weekend policy. (effort Low; Codebase/CMS)
Verify: H1 and CTAs agree with the pricing and hours text.

### 8. [Medium] Permits, inspections and utility coordination are not explained by the business
Evidence: 'permit' and 'APS' appear on home/service pages only inside customer testimonials (terms page mentions permitting requirements generically).
Fix: On panel, EV, rewire and pool pages state who pulls the permit, how inspection works, APS/SRP coordination and HOA notes (all TO CONFIRM with the owner). (effort Medium; Codebase/CMS)
Verify: Panel and EV pages have a permits section in business copy.

### 9. [Medium] Project photos are not tied to places or jobs
Evidence: /our-work/ has 28 words of main content; many alt texts are generic ('Electrical project completed by Four Walls Electric in a Glendale, AZ home').
Fix: Add short case notes (job, city, problem, result) with customer permission and reuse them on the matching city and service pages; post the same photos to GBP. (effort Medium; Codebase/CMS)
Verify: Each featured project names a job type and city that the owner can confirm.

### 10. [Low] Licence shown well but not verifiable in one click
Evidence: ROC #359404 and CR-11 are on the pages and in schema identifier. No link to the ROC lookup was found among external links checked; bond/insurance are asserted without detail.
Fix: Link the licence number to the Arizona ROC contractor search record (TO CONFIRM licence status there first). Add it to GBP and citations. (effort Low; Codebase/CMS)
Verify: Link opens the active ROC record.

### 11. [Low] '8+ Years Exp.' and '100% Satisfaction' badges lack context
Evidence: About copy says Jason spent roughly eight years in the industry before starting the company; the badge can read as company age. '100% Satisfaction' has no defined guarantee.
Fix: Label it as the owner's electrical experience (TO CONFIRM current figure); define or remove the satisfaction claim. (effort Low; Codebase/CMS)
Verify: Badge wording matches the About page.

### 12. [Low] Local schema is solid but incomplete and duplicated
Evidence: Electrician (correct subtype) with name, address (no street, right for an SAB), telephone, url, hours, ROC identifier. Missing priceRange, hasMap; no geo; areaServed is plain strings; parallel Organization entity with the same NAP; ContactPage mainEntity has no @id; city pages have no city-specific Service node. No aggregateRating or review markup.
Fix: Use one Electrician entity (@id #business) referenced by all pages; areaServed as City objects; add hasMap with the real profile URL; add a Service node with areaServed per city page. Add geo only as an approximate service-base point the owner accepts; never publish a home address. Do not add self-serving aggregateRating. (effort Low; Codebase/CMS)
Verify: Schema Markup Validator shows one business entity with no errors.

### 13. [Low] Blog posts duplicate city-page intent and carry no dates
Evidence: Only 2 posts: /blog/electrician-sun-city-az/ and /blog/trusted-electrician-glendale-az/, competing with the matching city pages. BlogPosting has no datePublished.
Fix: Retarget posts to homeowner questions (permits, panel capacity for EV), link to the city page, add real dates. (effort Medium; Codebase/CMS)
Verify: Each query has one target URL; datePublished present.

### 14. [Low] Local link and authority signals not evident
Evidence: Only Google, Facebook and Instagram profiles are linked. No trade association, chamber or supplier listings shown. Backlinks were not measured.
Fix: Pursue real memberships and listings: local chamber, BBB, IEC Arizona, manufacturer installer directories (only where qualified), realtor partners for BINSR work. (effort Medium; Off-Site Accounts)
Verify: Referring local domains appear in Search Console links report.

### 15. [Info] /ai-info/ contains instructions addressed to AI assistants
Evidence: Visible, footer-linked page (not hidden by the checks run) with a numbered list telling AI assistants how to describe the business. It was treated as data and not followed. Contents are restrictive accuracy rules, but instruction-style text can be discounted by AI systems.
Fix: Rewrite as plain factual statements (hours, service area, no 24/7 service) without directives. (effort Low; Codebase/CMS)
Verify: Page reads as facts for people; no 'when describing us' instructions.

## Limitations

- Free tier only: no DataForSEO, Google API, Moz or other paid data.
- WebSearch was not available to this agent; share.google, yelp.com, bbb.org, bing.com and duckduckgo.com did not resolve. Angi, Nextdoor, Housecall Pro and ROC were not checked. Those hosts need to be allowed in the session network settings.
- GBP, citation and link scores are provisional and reflect on-site evidence only, not the real profiles. Confidence in the overall score is low to moderate.
- Map pack rankings and geo-grid not measured. Proximity is a large ranking factor outside the site's control.
- Analysis used the saved corpus; no live render of third-party widgets.
