# Action Plan: extratouchcleaningspecialist.com

Audit 2026-12-21 · Health score 57/100 · Recheck 2027-01-20

Tags: **Priority** · **Surface** (Codebase/CMS, Off-Site Accounts, Hosting/DNS) · **Effort** · **Depends on / Unblocks** · **Verify** · **Leading indicator**

## Quick Wins (Days 1-7)

### Phase 1: Critical Fixes (Week 1)

| Task | Priority | Surface | Effort | Depends / Unblocks | Verify | Leading indicator |
|---|---|---|---|---|---|---|
| Fix the homepage 'Floor & Vent Cleaning' link: it points to /house-cleaning (404); change it to /floor-and-vent-cleaning | High | Codebase/CMS | Low | - | curl -I on every homepage link returns 200 | No 404s in GSC Pages report |
| Make hours and emergency claims match: either show real 24-hour water-damage availability (with an after-hours number) or remove '24HR' / 'around the clock' wording | High | Codebase/CMS | Low | Owner confirms real hours | Hours in footer, schema, GBP and copy all agree | - |
| Fix copy defects: 'Flloor' in the /floor-and-vent-cleaning title, 'n  eeds' in a homepage heading, 'house cleaning' wording on the floor page, duplicate Tile & Grout tile, empty 'License #' in the footer, empty 'Our Mission' heading | High | Codebase/CMS | Low | Licence number TO CONFIRM | Spell-check pass; footer shows a real licence number or the label is removed | - |
| Apply title/description rewrites (fixes/04-titles-and-descriptions.csv) and make each page have exactly one H1 that names the service and Sandy, UT | High | Codebase/CMS | Low | - | Titles contain service + city; one H1 per page | CTR and impressions in GSC |
| Check the apex domain https://extratouchcleaningspecialist.com/ (no www) from a normal browser; if it shows a certificate error, add the apex to the Duda SSL certificate and 301 it to https://www. | High | Hosting/DNS | Low | - | Apex loads over HTTPS and redirects to www with one 301 | - |
| Confirm the /reviews page shows reviews in a normal browser (widget was blocked in the audit sandbox) | Medium | Codebase/CMS | Low | - | Review cards visible; ideally some review text also in page HTML | - |
| Verify Google Search Console and Bing Webmaster Tools; submit the sitemap | High | Off-Site Accounts | Low | - | Sitemap status Success | Indexed pages and impressions |

## Strategic Investments (Weeks 2-8)

### Phase 2: High-Impact Improvements (Weeks 2-3)

| Task | Priority | Surface | Effort | Depends / Unblocks | Verify | Leading indicator |
|---|---|---|---|---|---|---|
| Deploy improved schema: fixes/01-organization-schema.jsonld (site-wide) and fixes/02-page-schema.jsonld (Service + BreadcrumbList) after filling TO CONFIRM fields | High | Codebase/CMS | Low | Depends on confirmed facts | Rich Results Test: 0 errors | - |
| Shrink the hero image: re-upload as WebP/AVIF under 200KB and fix the 6.45MB 1920w PNG preload | High | Codebase/CMS | Low | - | PageSpeed mobile LCP < 2.5s on / | CrUX LCP once eligible |
| Rename the 13 'Button' gallery links (or remove the links) and rewrite image alt text with service and location | Medium | Codebase/CMS | Low | - | No links with text 'Button' | - |
| Claim and complete Google Business Profile, Yelp, Facebook, Angi, Nextdoor and BBB with identical name, phone and service area; add sameAs to schema | High | Off-Site Accounts | Medium | Decide on one business name | Profiles live with matching NAP | GBP calls and direction requests |
| Add a sticky Call / Book bar on mobile so 'Book Online' is visible on every page | Medium | Codebase/CMS | Low | - | Book button visible in first mobile screen on all pages | Online bookings |
| Add trust block on About and service pages: owner name and photo, founding year, licence, insurance, IICRC/NADCA certifications, guarantee (TO CONFIRM) | High | Codebase/CMS | Low | Owner supplies facts | Facts visible and consistent with GBP | - |

### Phase 3: Content & Authority (Month 2)

| Task | Priority | Surface | Effort | Depends / Unblocks | Verify | Leading indicator |
|---|---|---|---|---|---|---|
| Create dedicated service pages: carpet cleaning, air duct cleaning, dryer vent cleaning, tile & grout, hardwood, water damage / flood, pet odor, carpet stretching & repair | High | Codebase/CMS | High | - | Each page 600+ useful words with process, what's included, FAQ | Long-tail service impressions |
| Create a /service-areas hub and location pages for the main towns (Sandy, Draper, Midvale, Cottonwood Heights, South Jordan...), each with real local detail, not a template | High | Codebase/CMS | High | Confirm which towns are served | Pages indexed; low overlap between pages | City + service impressions |
| Add pricing approach and an FAQ section (fixes/05-copy-and-offsite.md lists 17 questions); add FAQ content to service pages | Medium | Codebase/CMS | Medium | Owner confirms price ranges | FAQ visible on page | Question-query impressions |
| Ask happy customers for Google reviews after every job; show recent reviews as text on /reviews | High | Off-Site Accounts | Medium | Depends on GBP | GBP review count rising | Map-pack visibility |
| Replace the generic llms.txt with fixes/03-robots-or-llms.txt (facts filled in) | Low | Codebase/CMS | Low | - | /llms.txt shows phone, areas and services | - |

### Phase 4: Monitoring & Iteration (Ongoing)

| Task | Priority | Surface | Effort | Depends / Unblocks | Verify | Leading indicator |
|---|---|---|---|---|---|---|
| Re-run the 6 grounding queries, site: check and PageSpeed on 2027-01-20 | Medium | Codebase/CMS | Low | - | See recheck protocol | Brand/site appears in >= 2 of 6 queries |
| Monthly GSC review: indexed pages, queries per service and city page, 404s | Medium | Off-Site Accounts | Low | Depends on GSC | No new 404s | Impressions trend |

## 30-Day Recheck Protocol (2027-01-20)

- [ ] Homepage links all return 200 (no /house-cleaning)
- [ ] Titles/H1s include service + Sandy, UT; no 'Flloor'
- [ ] Re-run the 6 grounding queries from assistant_visibility
- [ ] PageSpeed Insights mobile for /, /carpet-cleaning
- [ ] Apex domain loads over HTTPS and 301s to www
- [ ] Rich Results Test on home and one service page
- [ ] GBP profile complete; review count noted

**Grounding queries to re-run:**

- "Extra Touch Cleaning Specialist Sandy UT"
- ""Extra Touch Cleaning" Sandy Utah 801-674-9509 OR yelp OR facebook"
- "carpet cleaning Sandy UT"
- "dryer vent cleaning Sandy Utah"
- "tile and grout cleaning Draper UT"
- "best carpet cleaner Sandy Utah reviews"

**Success thresholds:**
- www returns 301, and static assets have max-age ≥ 1 year.
- PageSpeed Insights mobile LCP < 2.5 s on `/`.
- Schema validates with 0 errors, and LocalBusiness and BreadcrumbList are detected.
- Caring.com and GBP name/phone match the site exactly.
- QOLS appears in at least 1 of the 6 grounding queries, starting with the brand queries.
- GSC shows all 29 sitemap URLs discovered and indexed.
