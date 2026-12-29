# SXO: riggscustom.com

**SXO Gap Score: 51/100** (separate from SEO Health Score)

## Page-type mismatch (primary finding): HIGH
Sampled results favour directories, with a smaller slot for contractor service-by-city pages and local project write-ups. Riggs has Chandler service pages only; its Gilbert/Mesa pages are generic and canonicalized to the homepage.

| Query | Dominant type | Share (approx.) | Other | Mismatch |
|---|---|---|---|---|
| kitchen remodeling Chandler AZ | Directory / lead-match (provider comparison) | about 7 of the 8 non-spam results in first 10 | 1 service-by-city contractor page; 2 spam-like docs/sites.google results | MEDIUM |
| bathroom remodel Gilbert AZ | Directory / lead-match | 9 of first 10 | 1 project case study (Houzz); competitor city pages just below | HIGH |
| bathroom remodel Mesa AZ | Directory / lead-match | 9 of first 10 | 1 contractor service-by-city page | HIGH |
| home remodeling contractor East Valley AZ | Directory / profile listings | 10 of first 10 | no contractor-owned page in first 10 | MEDIUM |

## SERP features and question signals
| Feature | Observation |
|---|---|
| AI Overview | Not observable via WebSearch |
| Featured Snippet | Not observable |
| People Also Ask | Live box hidden; question-mining fallback used |
| Local Pack | Not observable; expected for these local queries but unverified |
| Video/Image packs | Not observed |
| Discussions/Forums | None in sampled results (one Craigslist post) |
| Related Searches | Not observable |

Questions (Question-mining fallback, live Google PAA box hidden in WebSearch; some phrased from result themes): How much does a kitchen remodel cost in Chandler/Gilbert? / How much does a bathroom remodel cost in Gilbert/Mesa? / How long does a kitchen remodel take, including planning? / Do I need a permit in Chandler or Gilbert? / Do I need HOA approval? / Is the contractor ROC-licensed and well reviewed?

## User stories
- **Budget planner** (consideration): As a homeowner, I want a realistic price range, because this is a large spend, but I'm blocked by no figures on the site. Signal: cost pages and ranges in bathroom and cost searches.
- **Process planner** (consideration): As a homeowner living in the house, I want to know steps, duration and permits, because disruption worries me, but I'm blocked by no process or permit detail on service pages. Signal: permit and timeline results in question-mining search.
- **Trust verifier** (decision): As a cautious hirer, I want to confirm licence and reviews, because a bad contractor is costly, but I'm blocked by inconsistent facts and no review count. Signal: BBB, Angi and Thumbtack dominance; search guidance to check ROC.
- **Portfolio browser** (awareness): As a homeowner gathering ideas, I want local projects like mine, because I need to picture the result, but I'm blocked by uncaptioned gallery tiles. Signal: Houzz project and named-client case studies ranking.
- **Ready booker** (decision): As a homeowner ready to start, I want to request an estimate quickly and compare quotes, but I'm blocked by a detour to a long form. Signal: 'Compare Quotes' lead-match results.

## Persona scores (kitchen/bath service pages plus linked paths)
| Persona | Rel | Clarity | Trust | Action | Total | Rating | Fix |
|---|---|---|---|---|---|---|---|
| Budget planner | 9 | 6 | 8 | 12 | 35 | Critical Mismatch | Cost drivers and owner-approved ranges on service pages |
| Portfolio browser | 13 | 11 | 10 | 13 | 47 | Needs Work | Captioned, city-tagged project pages |
| Process planner | 14 | 13 | 13 | 15 | 55 | Needs Work | Numbered process plus permit/HOA FAQ |
| Trust verifier | 17 | 15 | 14 | 15 | 61 | Good | Consistent facts, review count, ROC lookup link |
| Ready booker | 19 | 18 | 15 | 18 | 70 | Good | Short embedded form on service and city pages |

## Gap analysis
| Dimension | Score | Evidence |
|---|---|---|
| Page Type | 9/15 | Chandler service pages fit; no fitting page for Gilbert/Mesa service queries |
| Content Depth | 6/15 | No cost, process or permit content on service pages |
| UX Signals | 9/15 | Clear CTA and phone; form only on /contact |
| Schema | 9/15 | Business, Service, FAQ, Breadcrumb present; location pages thin; self-serving Review nodes |
| Media | 8/15 | Before/after on home; gallery uncaptioned |
| Authority | 8/15 | Licence and BBB link; inconsistent years; no review count |
| Freshness | 2/10 | No dates on pages; sitemap has no lastmod |

## What works
- Kitchen and bathroom Chandler pages are the right type (dedicated service pages with H1 matching service plus city).
- Timelines answered on-page (kitchen 6-8 weeks, bathroom 3-4 weeks) and the bathroom FAQ names a waterproofing system (Schluter-Kerdi).
- ROC #359112, licensed/bonded/insured and tap-to-call appear at the top of pages; free estimate CTA is repeated.
- Owner story with family photo, 2-Year Labor Warranty claim, four named testimonials with city and project type, before/after sliders on home.
- Contact page states a 24-hour reply and business hours.

## Findings
### [High] No page matches 'bathroom/kitchen remodel Gilbert' or 'Mesa' intent
Sampled results for these queries are directory/lead-match pages plus service-by-city contractor pages (phxhomeremodeling.com/bathroom-remodeling/gilbert-az/, /bathroom-remodel/mesa-az/) and city project write-ups. Riggs service pages are titled and headed for Chandler only; /locations/gilbert and /locations/mesa target generic 'Home Remodeling' and canonicalize to the homepage.
- Fix: Fix canonicals first. Then deepen the Gilbert and Mesa pages with kitchen and bathroom sections holding real local projects, permit notes and price/timeline information. Add separate service-by-city pages only where there is genuinely unique project proof (the current location pages already share about 55% of sentences). (effort High; Codebase/CMS)
- Verify: Gilbert and Mesa URLs self-canonicalize and each names at least one real local project with scope and photos.

### [Critical] Location pages canonicalize to the homepage, removing the only city-specific landing pages
raw_canonical on /locations/gilbert, /locations/mesa and /locations/chandler is https://riggscustom.com/ (crawl-summary.json). Cross-reference the technical findings.
- Fix: Emit a self-referencing canonical on each page. (effort Low; Codebase/CMS)
- Verify: curl each /locations/* URL and check canonical equals the URL.

### [High] No pricing or budget information anywhere
No rendered page contains a dollar amount. Cost is a recurring theme in the sampled results (This Old House, ConsumerAffairs, Block Renovation, competitor cost page). Site says 'transparent pricing' but shows none.
- Fix: Add a 'What affects the cost' block with owner-supplied starting ranges by scope (TO CONFIRM; do not copy third-party figures), and a short FAQ answer on estimates and payment/financing (TO CONFIRM). (effort Medium; Codebase/CMS)
- Verify: Kitchen and bathroom pages have a cost section with owner-approved ranges or drivers.

### [High] Portfolio does not prove the local, per-project claims
/gallery has 24 img elements and filter tabs but its tiles read only 'View Project' plus a category: no city, scope, duration or description. Home 'Featured Projects' shows Gilbert/Chandler/Scottsdale/Mesa labels that all link to the generic /gallery. Bathroom-heavy grid with few kitchens.
- Fix: Publish 3-6 project write-ups (city, scope, before/after, duration; price band if the owner agrees) and link them from the matching service and city pages. Cities and details TO CONFIRM. (effort Medium; Codebase/CMS)
- Verify: Each featured project link opens its own detail view with city and scope.

### [High] Service pages lack process, project proof and local reviews
/services/kitchen-remodeling (862 words) and /services/bathroom-remodeling (782) list inclusions, problems and 3 FAQs, but show no step-by-step process, no before/after, no visible testimonials and no permit information. Before/after sliders exist only on the homepage.
- Fix: Add to each: numbered process (consult, design, selections, permits, build, walkthrough; TO CONFIRM), before/after pair, one matching attributed review, permit/HOA FAQ. (effort Medium; Codebase/CMS)
- Verify: Process section, project photos and a review are visible on both pages.

### [Medium] Booking path is a single long form
Service-page CTAs link to /contact; the form asks first name, last name, email, phone, city, service and project description (all required) plus an SMS consent line. No date/time booking option seen. Office hours Mon-Fri 8-5 only.
- Fix: Embed a shorter form (name, phone, city, service) on service and city pages, make description optional, and consider a consultation-time picker. Keep tap-to-call next to it. (effort Medium; Codebase/CMS)
- Verify: Submit test lead from a service page without navigating away.

### [Medium] Trust signals are inconsistent for a verifying buyer
Experience appears as '15+ Years', '8 years' and '18+ years'; two emails, with header text info@ linking to the gmail address; '5.0 Rating' shows no review count; BBB profile lists Tempe while schema says Chandler. All TO CONFIRM.
- Fix: Settle one experience statement that distinguishes owner from company, one email, show review count and source, and link the ROC number to the AZ ROC lookup. (effort Low; Codebase/CMS)
- Verify: Same figures on home, about and terms; mailto matches visible text.

### [Medium] Third-party profiles own most of the first page
Directory/marketplace results (Angi, HomeAdvisor, Thumbtack, Houzz, BBB, HomeGuide) make up most sampled results for all four money queries. Riggs did not appear in any sampled result set (sample is not a rank measurement).
- Fix: Claim or complete Houzz, BBB, HomeGuide/Thumbtack, Yelp and Google Business Profile with matching name/phone and real project photos. Check which profiles already exist first. (effort Medium; Off-Site Accounts)
- Verify: Profiles exist with identical name, phone and website.

### [Low] 'East Valley' is not in the home title or H1
Home title and H1 say 'Home Remodeling Contractor Chandler AZ'; East Valley appears only in body and footer copy.
- Fix: Add 'East Valley' to the H1 subhead or a services H2; keep Chandler in the title. (effort Low; Codebase/CMS)
- Verify: H1 area or H2 contains 'East Valley'.

## Limitations
- SXO Gap Score is separate from the SEO Health Score.
- SERP sample is from the WebSearch tool (US, not geo-located, 6 queries): not Google positions, no local pack, ads, AI Overview, PAA or related searches. Classification counts are approximate.
- Competitor pages were judged from result titles/snippets, not fetched.
- Persona and dimension scores are analyst judgement from saved HTML; no analytics or conversion data.
- Review widget (links.riggscustom.com) and LeadConnector chat were not rendered/verified; above-the-fold layout not visually tested.

Follow-ups: /seo local (GBP, profiles), /seo content (E-E-A-T).
