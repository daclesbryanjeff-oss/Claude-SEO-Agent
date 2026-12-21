# SXO Findings (SXO Gap Score: not computed)

## What works
- Clear primary CTA: Book Online (Housecall Pro) plus tel: link repeated on every page and after every service block (home.html, carpet_cleaning.html)
- Service-per-section structure with anchor deep links (/carpet-cleaning#StainRemoval, /floor-and-vent-cleaning#AirDuctandDryerVentClean)
- Service area list (12 areas) on homepage; 24HR water damage service stated on /carpet-cleaning
- Hours, phone and email visible in footer on every page

## Findings
### [High] Page-type mismatch: SERP rewards dedicated service/location pages and directories; site has 5 pages, 2 are mega-pages
WebSearch for 'carpet cleaning Sandy UT', 'dryer vent cleaning Sandy UT', 'tile and grout cleaning Sandy UT' returned mostly directories/lead-gen (Angi, HomeAdvisor, Thumbtack, BBB) plus franchise per-service/per-city pages (Oxi Fresh has separate Sandy pages for carpet, tile and grout, commercial; Stanley Steemer Sandy location page; Dryer Vent Wizard geo page for Sandy). The target packs 7 carpet services into /carpet-cleaning and air duct/dryer vent, tile/grout, hardwood into /floor-and-vent-cleaning, each a few sentences under an anchor. No standalone page can match dryer vent, tile and grout, or water damage intent. Live Google local pack not observable via WebSearch (limitation); local pack is expected for these queries.
- Fix: Create dedicated pages: dryer vent cleaning, air duct cleaning, tile and grout, water damage/flood restoration, pet stain/odor, hardwood. Give each its own title, H1, FAQ, process, schema and Book Online CTA. Keep hub pages. (effort Medium, Codebase/CMS)
- Verify: sitemap lists a URL per service; each ranks for its own '<service> Sandy UT' query

### [High] No location pages; areas are a plain list
Home lists Sandy, Draper, Midvale, Cottonwood Heights, White City, Union, Alta, Willow Creek, Granite, Bell Canyon, Little Cottonwood, Eastridge as unlinked text. Competitors (Oxi Fresh, Dryer Vent Wizard) use geo pages and name ZIPs (84070/84092/84093/84094). Mismatch for 'near me' and city+service queries.
- Fix: Build city pages for Sandy, Draper, Midvale, Cottonwood Heights with real local content (neighborhoods, job photos, reviews from that area); link from homepage list; add areaServed to schema. (effort Medium, Codebase/CMS)
- Verify: each listed area name links to its own indexable page

### [High] Reviews page contains no reviews in the saved DOM
pages/reviews.html text is only heading 'Read Our Customer Reviews' plus the nav/CTA/footer; 175 words and no review text, names or ratings. Likely a blocked third-party widget (hosts blocked in render, so TO VERIFY live). Homepage says 'Read our Reviews'. Footer shows an empty 'License #' label. SERP competitors show star averages and counts (e.g. Oxi Fresh 4.7 from 86 reviews on its page, per WebSearch snippet).
- Fix: Render reviews as static HTML (name, date, service, quote) with Review/AggregateRating only if real; surface 2-3 reviews on home and service pages; link Google/Yelp profiles; fill or remove empty 'License #' (TO CONFIRM licence number). (effort Low, Codebase/CMS)
- Verify: view-source of /reviews contains review text; no empty License # label

### [High] No price signals or process description
No dollar amounts, 'free estimate', per-room/sq ft model, dry time or steps found on any page (grep for $ digits = 0 in all five pages). SERP aggregators lead with price ranges (HomeAdvisor Sandy avg about $228 carpet, Angi $307 duct/vent per snippets; third-party, unverified). Service copy is generic ('advanced techniques').
- Fix: Add 'how it works' (quote, arrive, clean, dry time), what is included, starting prices or a pricing basis (TO CONFIRM actual prices), and an FAQ. (effort Low, Codebase/CMS)
- Verify: each service page has pricing basis + 4-step process + FAQ

### [Medium] Dryer vent fire-safety and water-damage intents are under-served
Dryer vent is one paragraph under a mixed H2 'Air Duct & Dryer Vent Cleaning' (mentions 'fire risks' only generally). 24HR water damage is two sentences with no response time, equipment, insurance or drying-verification detail. Both are high-urgency intents where trust and speed decide.
- Fix: Dedicated dryer vent page (warning signs, frequency, before/after) and an emergency page with call-first CTA and tel: link above fold; confirm 24/7 claim vs. posted Mon-Fri 10-4 hours (TO CONFIRM). (effort Medium, Codebase/CMS)
- Verify: emergency page ranks/answers 'flood carpet cleanup Sandy UT'; hours consistent

### [Medium] Conflicting availability signals and broken nav link
/carpet-cleaning says team is 'available around the clock' while footer/schema hours are Mon-Fri 10:00-4:00, Sat-Sun closed. Homepage links 'Floor & Vent Cleaning' to /house-cleaning (404) (pages/house_cleaning.html is the Duda not-found page); floor page also says 'professional house cleaning service', a service not offered.
- Fix: Reconcile hours vs 24HR wording (add emergency line hours); fix the link to /floor-and-vent-cleaning; remove house cleaning wording. (effort Low, Codebase/CMS)
- Verify: no /house-cleaning links; hours text consistent

### [Medium] Trust signals weak: yahoo email, no license, no named owner or guarantee
Contact is a yahoo.com address, License # blank, no insurance/guarantee/certifications text found; About page not scored for credentials here (see content/local findings). 'See our work' gallery has 13 'Button' links with no captions or before/after labels.
- Fix: Add domain email, license/insured statement (TO CONFIRM), satisfaction guarantee wording (TO CONFIRM), captioned before/after gallery. (effort Low, Codebase/CMS)
- Verify: footer shows real license; gallery items have captions

## Notes
- User stories (signal -> need): (1) Homeowner with pet stains/odor: SERP shows Oxi Fresh/Stanley Steemer service pages, site has only a short Stain Removal/Odor blurb with no pet-specific proof (consideration). (2) Landlord move-out: aggregator results show quote-comparison and fast booking; site has no move-out/rental/commercial page, no turnaround or invoice info (decision). (3) Flood/water damage: 24HR claim, no dedicated page, hours conflict, no call-first emergency CTA (decision/urgent). (4) Dryer vent fire-safety: dryer-vent SERP led by Dryer Vent Wizard geo page, Angi, BBB category; site lacks safety education, warning signs, pricing (awareness).
- Persona scores (0-100, qualitative; Relevance/Clarity/Trust/Action style): Price/process-seeking homeowner 35 (no prices, no steps, generic copy); Trust-seeking cautious homeowner/landlord 38 (reviews empty, license blank, yahoo email, 5-page thin site); Ease-of-booking user 72 (Book Online and tel: everywhere; Housecall Pro widget not testable here; hours limited Mon-Fri 10-4).
- Dominant SERP type estimate: directory/aggregator and franchise location/service pages (about 70% of the roughly 15 results per query by title inspection); target is a small multi-service brochure site -> mismatch rated HIGH.
- Limitations: live Google SERP features (local pack, PAA, AI Overview) not visible via WebSearch; question-mining fallback not run due to search budget; rankings of the target not observed; booking widget and reviews widget blocked in sandbox render; prices cited are third-party aggregator snippets, unverified.
- Cross-skill: /seo local for GBP/Yelp/citations, /seo schema for Service/areaServed, /seo content for E-E-A-T.