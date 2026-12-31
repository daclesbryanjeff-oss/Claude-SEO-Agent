# Action Plan: fourwallselectric.com

Audit 2026-12-31 · Health score 61/100 · Recheck 2027-01-30

Tags: **Priority** · **Surface** (Codebase/CMS, Off-Site Accounts, Hosting/DNS) · **Effort** · **Depends on / Unblocks** · **Verify** · **Leading indicator**

## Quick Wins (Days 1-7)

### Phase 1: Critical Fixes (Week 1)

| Task | Priority | Surface | Effort | Depends / Unblocks | Verify | Leading indicator |
|---|---|---|---|---|---|---|
| Fix the broken 'View All Service Areas' link: create a real /service-areas/ page listing the 9 towns (or point the 21 links and the 9 city breadcrumbs to /#service-areas) | Critical | Codebase/CMS | Low | Unblocks clean breadcrumbs | curl /service-areas/ shows its own title and canonical; no page links to a 404 | No soft 404 in GSC |
| Return a real 404 (or noindex) for unknown URLs, and 301 old URLs such as /panel-upgrades, /about-3 and no-slash variants (/about to /about/) | High | Codebase/CMS | Medium | Platform support may be needed | curl -I /this-page-does-not-exist/ returns 404; /panel-upgrades 301s to /electrical-panel-upgrades/ | Soft 404 count in GSC falls |
| Strip GPS location data from the 11 project photos, re-upload them and delete the originals | High | Codebase/CMS | Low | - | No live photo returns GPS EXIF tags | - |
| Compress and resize images: serve WebP at display size through the image resizer (images.leadconnectorhq.com), shrink the 593 KB icon, add width/height | High | Codebase/CMS | Medium | - | Homepage image weight under 3 MB; /our-work/ mobile LCP under 4 s | PageSpeed mobile score |
| Remove the 'Guidance for AI Assistants' instructions from /ai-info/ and llms-full.txt; keep the plain business facts | High | Codebase/CMS | Low | - | /ai-info/ has no instructions aimed at AI models | - |
| Align offers: replace 'Free Quote' / 'Free Consultation' with wording that matches the $189 diagnostic (credited toward the repair) | High | Codebase/CMS | Low | Owner confirms when estimates are free | No page says 'free' next to the $189 fee | Lead quality |
| Deploy fixes/01-organization-schema.jsonld (one business entity) and fix the breadcrumbs (fixes/02, fixes/03) | Medium | Codebase/CMS | Low | Depends on the /service-areas/ fix | Rich Results Test: 0 errors; every #organization reference resolves | - |

## Strategic Investments (Weeks 2-8)

### Phase 2: High-Impact Improvements (Weeks 2-3)

| Task | Priority | Surface | Effort | Depends / Unblocks | Verify | Leading indicator |
|---|---|---|---|---|---|---|
| Show the 35-review block once (homepage or a /reviews/ page) and use 3-4 town- or service-matched reviews per page, with a link to the Google profile and the review count | High | Codebase/CMS | Medium | - | Testimonial block is on no more than 2 pages | - |
| Make /our-work/ a real project page: town, job, short description and before/after for each photo | High | Codebase/CMS | Medium | Owner supplies project details | Page has 400+ words of real project text | Our Work impressions |
| Correct directory listings (Yelp, BuildZoom, state-filing sites) so address, hours and offers match the website; claim and complete the Google Business Profile | High | Off-Site Accounts | Medium | Owner decides whether to show a street address | Each listing shows the same name, phone, hours and service area | Map-pack visibility |
| Apply the title and description rewrites in fixes/04-titles-and-descriptions.csv | Medium | Codebase/CMS | Low | - | No title over 60 characters, no description over 160 | CTR in GSC |
| Hide the cookie banner behind a small bar on mobile so it no longer covers the call bar and hero buttons | Medium | Codebase/CMS | Low | - | At 390 px the Call button is visible with the banner open | Calls from mobile |
| Clarify trust claims: '8+ Years Exp.' (owner's experience, not company age), link '5.0 Google Rating' to the profile with the review count, publish the 2-year warranty terms | Medium | Codebase/CMS | Low | Owner confirms figures | Each claim links to or states its source | - |

### Phase 3: Content & Authority (Month 2)

| Task | Priority | Surface | Effort | Depends / Unblocks | Verify | Leading indicator |
|---|---|---|---|---|---|---|
| Rewrite the 9 town pages with real local proof: jobs done in that town, neighbourhoods, common home types and panel issues, a real local review | High | Codebase/CMS | High | Depends on the review block clean-up | Town pages share under 30% of their sentences | Impressions per town page |
| Settle the Glendale overlap: homepage = main Glendale page; re-angle /electrician-glendale-az/ and turn the Glendale blog post into a 'how to choose an electrician' guide; re-angle or 301 the Sun City post | Medium | Codebase/CMS | Medium | - | One URL gets most impressions for 'electrician glendale az' | - |
| Add useful depth to the panel and EV pages: price ranges, APS/SRP and permit steps, common panel brands (TO CONFIRM which the business handles) | Medium | Codebase/CMS | Medium | Owner confirms price ranges | Pages answer cost and permit questions | Question-query impressions |
| Add a realtor/BINSR section to the real-estate repairs page: turnaround, documentation, how to send the inspection report | Medium | Codebase/CMS | Medium | - | Section live | Realtor leads |
| Add dates and the owner as author on blog posts; add an About page Person profile (fixes/03) | Low | Codebase/CMS | Low | - | Posts show datePublished and an author | - |
| Ask every customer for a Google review after each job | High | Off-Site Accounts | Low | Depends on GBP access | Review count rising monthly | Map-pack visibility |

### Phase 4: Monitoring & Iteration (Ongoing)

| Task | Priority | Surface | Effort | Depends / Unblocks | Verify | Leading indicator |
|---|---|---|---|---|---|---|
| Re-run the 6 grounding queries, soft 404 checks, photo GPS check and lab speed test on 2027-01-30 | Medium | Codebase/CMS | Low | - | See recheck protocol | Brand appears in 5 of 6 queries |
| Verify Google Search Console and Bing Webmaster Tools, submit the sitemap and review indexed pages and soft 404s monthly | Medium | Off-Site Accounts | Low | - | Sitemap status Success | Indexed pages and impressions trend |

## 30-Day Recheck Protocol (2027-01-30)

- [ ] /service-areas/ is a real page or no longer linked
- [ ] curl -I on a made-up URL returns 404
- [ ] /panel-upgrades and /about 301 to the right pages
- [ ] No live photo returns GPS EXIF tags
- [ ] Homepage image weight under 3 MB (lab)
- [ ] /ai-info/ has no AI-directed instructions
- [ ] Re-run the 6 grounding queries
- [ ] Rich Results Test: one business entity, no undefined @id

**Grounding queries to re-run:**

- "Four Walls Electric Glendale AZ"
- "electrician Glendale AZ"
- "panel upgrade Glendale AZ"
- "EV charger installation Glendale AZ"
- "Jason Walls electrician"
- "Four Walls Electric reviews BBB Yelp ROC 359404"

**Success thresholds:**
- www returns 301, and static assets have max-age ≥ 1 year.
- PageSpeed Insights mobile LCP < 2.5 s on `/`.
- Schema validates with 0 errors, and LocalBusiness and BreadcrumbList are detected.
- Caring.com and GBP name/phone match the site exactly.
- QOLS appears in at least 1 of the 6 grounding queries, starting with the brand queries.
- GSC shows all 29 sitemap URLs discovered and indexed.
