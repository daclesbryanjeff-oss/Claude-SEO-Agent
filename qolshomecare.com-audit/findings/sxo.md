# SXO Findings: qolshomecare.com (audit 2026-12-01)

**SXO Gap Score: 58/100** (separate from SEO Health Score). Method: SERP backwards analysis via WebSearch (4 queries, top ~15-20 results each) vs. saved corpus (raw/crawl-summary.json, raw/pages/*.html). No live fetch, no Google PAA/AI Overview visibility (limits below).

## 1. SERP consensus by query
| Query | Dominant types (observed) | Where QOLS-type page fits |
|---|---|---|
| home care Sun City AZ | Franchise location pages (Home Instead /817, ComForCare, Comfort Keepers, Amada) + directories (Caring.com /in-home-care/arizona/sun-city, A Place for Mom /home-care/arizona/sun-city, Care.com x3, BBB). ~60% directory/listing, ~40% agency location pages. | QOLS /locations/sun-city/ is correct type (agency location page) but competes with franchise sites and directories; no listing/review signal shown |
| in-home care Surprise AZ | Home Instead (4 URLs), Caring.com city hub, Care.com x3, ComForCare, Amada | Same: /locations/surprise/ is right type |
| 24 hour home care Peoria AZ | Home Instead per-neighborhood service-area pages (home-care-in-peoria-arizona etc.), ComForCare, CareScout/Care.com/AgingCare directories, one live-in-care service page | QOLS has no Peoria 24-hour page; /services/24-hour-care/ (755 words, "West Valley") and /locations/peoria/ split intent |
| cost of home care Arizona 2026 | Care.com city cost pages (Phoenix, Surprise, Scottsdale...), A Place for Mom/Stacker, CareYaya state guide, Caring.com (Genworth 2021 data) | QOLS /resources/cost-of-home-care-west-valley/ is a calculator (type: tool/estimator), local to West Valley, not state/Arizona framed |

Consensus: local-modified queries = agency location page + directory listing mix (confidence ~60-70%, judgement from result lists). Cost query = informational cost guide with per-city data (confidence ~85%).

## 2. Page-type mismatch
- Core local queries: **ALIGNED/MEDIUM**. QOLS has location pages (Sun City, Surprise, Goodyear, Peoria) matching the agency-location type. Gap is depth/proof, not type.
- Homepage title/H1 "Trusted In-Home Senior Care in Sun City, AZ" targets Sun City but the homepage also serves as a 5-city hub: **MEDIUM** intent dilution (homepage vs /locations/sun-city/ cannibalize "home care Sun City").
- 24-hour Peoria: **HIGH** gap. Competitors have service x city pages; QOLS has none (only service page + city page).
- Cost query: **MEDIUM**. SERP rewards a cost guide with hourly/monthly ranges, state/city comparison, sources and FAQ; QOLS offers a slider estimator (4h x 3d to 24/7 at $37-$46/hr) with a short static fallback and no Arizona/market benchmark. Note: QOLS rate sits above Care.com city averages seen (about $21-$28/hr, platform starting rates, different basis); the page gives no context for the premium.
- Missing page types observed in SERP: no city pages for Avondale, Sun City West, Litchfield Park, Buckeye, Glendale though all are in areaServed schema (home.html JSON-LD). Sitemap has 29 URLs, only 4 locations.

## 3. SERP features and question signals
| Feature | Observed | Notes |
|---|---|---|
| AI Overview | Not determinable (WebSearch returns summaries, not live SERP) | Treat as likely for cost queries; unverified |
| Featured snippet | Not determinable | |
| People Also Ask | Hidden in WebSearch | Question-mining fallback (live Google PAA box hidden in WebSearch) below |
| Video/Image packs | Not observable | |
| Local pack | Not observable; directory + BBB (bbb.org Sun City) presence implies strong local/trust layer | Recommend /seo local |
| Discussions/Forums | None in results seen | AgingCare local listing appeared for Peoria |
| Related searches | Not observable | |

Question-mining fallback (live Google PAA box hidden in WebSearch), derived from result snippets and QOLS' own FAQ: How much does 24-hour home care cost in Arizona? Is 24-hour care shift-based or live-in? Does Medicare/AHCCCS/VA pay for home care? What is the difference between home care and home health? How do I choose an agency (licensing, caregiver screening)? Can care start same day? Do you serve my ZIP?
QOLS already answers several (FAQ on Sun City page: companies providing care, companionship while family away, 8-12 hour/overnight; billing block lists private pay, LTC insurance, VA, reverse mortgage). Not answered: AHCCCS/Medicare, licensing/insurance/bonding, caregiver screening, live-in vs shift.

## 4. User stories (signal -> story)
1. Awareness, adult child out of area: "As a daughter in another state, I want to know when a parent needs help and what it costs, so I can plan." Signal: Care.com/APFM cost pages and Caring.com city hubs show cost first. QOLS has /resources/when-to-start-home-care/ and cost estimator (OK).
2. Consideration, adult child comparing agencies: "I want proof of licensing, caregiver screening and reviews to shortlist 3 agencies." Signal: directory results show ratings/review counts (e.g., 4.7 from 45 reviews on Caring.com listing). QOLS shows no ratings, review count or license number in corpus; only a "Share your experience on Google" link in footer. Gap.
3. Decision, hospital discharge planner/family: "I need care to start within 24-48 hours and a clear person to call." Signal: Home Instead/ComForCare 24/7 messaging; QOLS has /services/same-day-care/ and /specialty/post-hospital/ plus /referral-partners/ (good), but form is routed through FormSubmit and states "For help today, please call."
4. Decision, senior self-referring: "I want a simple phone number and plain language." QOLS click-to-call (623) 806-0751 in header and sticky "Call Now" (good).
5. Consideration, family needing round-the-clock: "I want to know if 24-hour means live-in or shifts and what it costs per week." Signal: Peoria SERP snippet contrasts live-in vs shift 24-hour. QOLS gives $6,216-$7,728/week for 24/7 on estimator page (strong, differentiating) but 24-hour service page does not explain model.

## 5. SXO Gap analysis (100 pts)
| Dimension | Score | Evidence |
|---|---|---|
| Page Type (15) | 11 | Location/service/resource types match SERP; missing service x city and 5 other cities |
| Content Depth (15) | 8 | Most pages 300-500 words (location pages 487-638; home 1288; 24-hour 755); competitor franchise pages and cost guides are deeper; no data citations |
| UX Signals (15) | 12 | Sticky call, 2-minute form, plain nav, cost transparency; form via third-party FormSubmit; location pages lack inline form |
| Schema (15) | 6 | Every page has same Organization+WebPage graph; no LocalBusiness/HomeAndBusinessService, FAQPage, Service on pages, BreadcrumbList, no aggregateRating |
| Media (15) | 6 | Illustrations only; 2+ imgs per page with empty alt (home: 12 imgs, 2 empty alt); no real caregiver/owner imagery beyond team photos; no video |
| Authority (15) | 6 | No visible reviews, license, insurance/bonding or accreditation in corpus; no directory/citation evidence; 2012 founding and owner bios are strong |
| Freshness (10) | 9 | Footer (c) 2026; dated Genworth-style data absent (good) but no "last updated" on cost page |
| **Total** | **58** | |

## 6. Persona scoring (Relevance/Clarity/Trust/Action, 25 each)
| Persona | Homepage | /get-care-now/ | /locations/sun-city/ |
|---|---|---|---|
| Adult child researching for parent | 21/22/14/22 = 79 | 20/21/13/21 = 75 | 20/20/13/17 = 70 |
| Hospital discharge planner | 15/17/12/16 = 60 | 15/18/12/18 = 63 | 14/15/11/15 = 55 |
| Senior self-referring | 19/22/15/23 = 79 | 18/20/14/22 = 74 | 18/20/14/18 = 70 |
| Out-of-state family / seasonal resident | 17/19/13/19 = 68 | 16/18/12/19 = 65 | 19/19/13/16 = 67 |
| Price-comparing family | 17/18/14/20 = 69 | 20/20/15/20 = 75 | 17/17/13/16 = 63 |
Scores are analyst judgement from page text, not user testing. Weakest: discharge planner (no clinical-credentials, no referral CTA on core pages; /referral-partners/ is in footer only) and Trust across all personas (12-15/25).
Improvements, weakest first: (1) discharge planner: add referral/discharge CTA and "same-day start conditions" to home + post-hospital page; (2) Trust: visible Google review count/rating (TO CONFIRM actual), AZ licensing/insurance/screening statement (TO CONFIRM), owner photos near CTAs; (3) location pages: embed short form or phone block above fold, add neighborhood/ZIP lists, local facts.

## Findings summary
1. HIGH: Trust signals absent (reviews, licensing, insurance) vs directories that foreground ratings.
2. HIGH: No service x city pages (24-hour care Peoria etc.) and five areaServed cities lack pages.
3. MEDIUM: Schema generic (Organization only on all 29 pages); add LocalBusiness-class, FAQPage on FAQ-bearing pages, Service, BreadcrumbList.
4. MEDIUM: Homepage vs /locations/sun-city/ intent overlap.
5. MEDIUM: Cost page lacks Arizona/market benchmark, sourcing, and rationale for $37-$46/hr; opportunity for state-level cost guide.
6. MEDIUM: Thin location pages (487-638 words) near-templated structure.
7. LOW: Empty alt on decorative/team imgs (e.g., homepage first and last image).
8. LOW: Form depends on third-party FormSubmit; no confirmation/speed-to-lead promise.

## Limitations
No live SERP (PAA, AI Overview, local pack, snippets unobservable); no rank/traffic/GSC data; competitor depth estimated from snippets only; rendered competitor pages not fetched (no DNS); persona scores are heuristic; cross-skill: /seo local, /seo schema, /seo content.
