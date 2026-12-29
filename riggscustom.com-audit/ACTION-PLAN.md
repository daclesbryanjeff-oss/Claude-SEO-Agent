# Action Plan: riggscustom.com

Audit 2026-12-29 · Health score 48/100 · Recheck 2027-01-28

Tags: **Priority** · **Surface** (Codebase/CMS, Off-Site Accounts, Hosting/DNS) · **Effort** · **Depends on / Unblocks** · **Verify** · **Leading indicator**

## Quick Wins (Days 1-7)

### Phase 1: Critical Fixes (Week 1)

| Task | Priority | Surface | Effort | Depends / Unblocks | Verify | Leading indicator |
|---|---|---|---|---|---|---|
| Set each page's canonical URL to itself on the 16 pages that point to the homepage (/about, /services, /gallery, /testimonials, /contact, /locations, all 8 /locations/* pages, /privacy-policy, /terms-and-conditions); also fix og:url | Critical | Codebase/CMS | Low | Unblocks indexing of city, about and contact pages | curl each URL: <link rel=canonical> equals the page's own URL; GSC URL Inspection 'User-declared canonical' = page | City pages appear in site:riggscustom.com and GSC impressions |
| Remove the two testimonials ('Sarah & Mike T.', 'David R.') that are relabelled with each city on the 8 location pages; use only real, city-correct reviews with permission | Critical | Codebase/CMS | Low | Owner confirms which reviews are real and where they came from | Each testimonial appears once, with its true city | - |
| Strip GPS location data (EXIF) from all project photos and re-upload; delete the originals from the media library | High | Codebase/CMS | Low | - | No live image returns GPS tags (exiftool -gps:all) | - |
| Make the header email link match its text: mailto:info@riggscustom.com (or show the Gmail address), on all 23 pages | High | Codebase/CMS | Low | Owner chooses one public email | Clicking the email opens the address shown | Email leads |
| Remove self-serving Review JSON-LD from the home and 6 service pages; deploy fixes/01-organization-schema.jsonld (one business entity, Facebook/Instagram/BBB sameAs) | High | Codebase/CMS | Low | Depends on confirmed email | Rich Results Test: 0 errors, no Review on the business | - |
| Give /services, /locations, /privacy-policy and /terms-and-conditions their own titles and descriptions (fixes/04-titles-and-descriptions.csv) | High | Codebase/CMS | Low | - | No duplicate titles in a crawl | CTR in GSC |
| Return a real 404 for unknown URLs (e.g. /locations/zzz currently builds a 'Zzz AZ' page) and noindex /thank-you | High | Codebase/CMS | Medium | Platform support may be needed | curl -I /locations/zzz returns 404 | No soft-404s in GSC |
| Add 'Sitemap: https://riggscustom.com/sitemap.xml' to robots.txt; verify Google Search Console and Bing Webmaster Tools and submit the sitemap; use URL Inspection to confirm what Googlebot receives | High | Off-Site Accounts | Low | Depends on canonical fix | Sitemap status Success; rendered HTML in URL Inspection shows content | Indexed pages rise |

## Strategic Investments (Weeks 2-8)

### Phase 2: High-Impact Improvements (Weeks 2-3)

| Task | Priority | Surface | Effort | Depends / Unblocks | Verify | Leading indicator |
|---|---|---|---|---|---|---|
| Resize photos to web size (max ~2000px, WebP/AVIF, under 300KB) and lazy-load everything below the fold; add width/height | High | Codebase/CMS | Medium | - | Homepage image weight under 3MB; PageSpeed mobile LCP < 2.5s | CrUX LCP once eligible |
| Fix mobile layout: remove horizontal overflow on service and location pages; make the cookie notice smaller so it doesn't cover the hero buttons; label the menu and call icon buttons | Medium | Codebase/CMS | Low | - | scrollWidth = 390 at 390px; buttons have accessible names | Mobile estimate requests |
| Make the estimate form check the server response before showing /thank-you, and include the SMS consent value in the submission | High | Codebase/CMS | Low | - | A rejected submission shows an error; CRM receives sms_consent | No lost leads |
| Confirm and align trust facts: years in business ('15+ Years' vs '8 years' project management), '5.0 Rating', 'Hundreds of Projects', BBB city (Tempe vs Chandler), ROC #359112 status and class; remove absolute guarantees that conflict with the 2-year warranty | High | Codebase/CMS | Low | Owner supplies facts | Same facts on site, GBP, BBB and ROC record | - |
| Complete Google Business Profile, Houzz, Angi, Yelp and Nextdoor with one name ('Riggs Custom Renovations'), phone and service area; add them to sameAs | High | Off-Site Accounts | Medium | Decide on name and whether to show an address | Profiles live with matching details | GBP calls |

### Phase 3: Content & Authority (Month 2)

| Task | Priority | Surface | Effort | Depends / Unblocks | Verify | Leading indicator |
|---|---|---|---|---|---|---|
| Rewrite the 8 city pages with real local content: projects completed in that city (with photos), local permit notes, neighbourhoods, a real local review | High | Codebase/CMS | High | Depends on canonical fix | Pages share < 30% of sentences | City-page impressions |
| Add kitchen and bathroom pages for Gilbert and Mesa (or city sections on the service pages), plus a cost guide with real price ranges | High | Codebase/CMS | High | Owner confirms price ranges | Pages live and indexed | Service + city impressions |
| Turn the gallery into project case studies: city, scope, timeline, before/after | Medium | Codebase/CMS | Medium | - | Each project has a caption with city and scope | Gallery engagement |
| Add a clear process page/section (consultation, design, permits, build, warranty) and show FAQ answers as visible text | Medium | Codebase/CMS | Medium | - | FAQ answers present in page HTML | Question-query impressions |
| Ask every client for a Google review after each job | High | Off-Site Accounts | Low | Depends on GBP | Review count rising monthly | Map-pack visibility |
| Publish llms.txt from fixes/03-robots-or-llms.txt once TO CONFIRM items are cleared | Low | Codebase/CMS | Low | - | /llms.txt returns 200 | - |

### Phase 4: Monitoring & Iteration (Ongoing)

| Task | Priority | Surface | Effort | Depends / Unblocks | Verify | Leading indicator |
|---|---|---|---|---|---|---|
| Re-run the 6 grounding queries, canonical check and PageSpeed on 2027-01-28 | Medium | Codebase/CMS | Low | - | See recheck protocol | Brand appears in >= 2 of 6 queries |
| Monthly GSC review: indexed pages, canonical warnings, soft 404s, queries per city page | Medium | Off-Site Accounts | Low | Depends on GSC | No 'Google chose different canonical' warnings | Impressions trend |

## 30-Day Recheck Protocol (2027-01-28)

- [ ] Every page's canonical equals its own URL (curl)
- [ ] Each testimonial appears once with its true city
- [ ] No live photo returns GPS EXIF tags
- [ ] Header mailto matches the visible email
- [ ] /locations/zzz returns 404
- [ ] Re-run the 6 grounding queries
- [ ] PageSpeed Insights mobile for / and /gallery
- [ ] Rich Results Test: no Review on the business entity

**Grounding queries to re-run:**

- "Riggs Custom Renovations"
- "Riggs Custom Renovations Chandler AZ"
- "kitchen remodeling Chandler AZ"
- "bathroom remodel Gilbert AZ"
- "home remodeling contractor Chandler"
- "how much does a bathroom remodel cost in Chandler AZ"

**Success thresholds:**
- www returns 301, and static assets have max-age ≥ 1 year.
- PageSpeed Insights mobile LCP < 2.5 s on `/`.
- Schema validates with 0 errors, and LocalBusiness and BreadcrumbList are detected.
- Caring.com and GBP name/phone match the site exactly.
- QOLS appears in at least 1 of the 6 grounding queries, starting with the brand queries.
- GSC shows all 29 sitemap URLs discovered and indexed.
