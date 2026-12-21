# Cluster / Keyword & Gap Findings (Audit Mode)

Data source: WebSearch (10 queries), keyword-discovery.json. No volume/difficulty/CPC/position (null). Autocomplete not used.

## Keyword Opportunity Table

| Keyword | Intent | Target | Coverage | Priority |
|---|---|---|---|---|
| carpet cleaning Sandy UT | Transactional/local | https://www.extratouchcleaningspecialist.com/carpet-cleaning | Partial: city only in homepage H2; /carpet-cleaning lacks city in title/H1 (verify) | High |
| carpet cleaning Draper UT | Transactional/local | NEW /carpet-cleaning-draper-ut | None (city name listed on homepage only) | High |
| carpet cleaning Midvale UT | Transactional/local | NEW /carpet-cleaning-midvale-ut | None | High |
| carpet cleaning Cottonwood Heights UT | Transactional/local | NEW /carpet-cleaning-cottonwood-heights-ut | None | High |
| carpet cleaning South Jordan UT | Transactional/local | NEW /carpet-cleaning-south-jordan-ut | None (not in listed service areas; TO CONFIRM service) | Medium |
| carpet cleaning near me | Transactional/local | https://www.extratouchcleaningspecialist.com/ | Weak: no LocalBusiness areaServed or city-bearing title | Medium |
| air duct cleaning Sandy UT | Transactional/local | https://www.extratouchcleaningspecialist.com/floor-and-vent-cleaning | Partial: combined page, not a dedicated air duct page | High |
| dryer vent cleaning Sandy UT | Transactional/local | NEW /dryer-vent-cleaning | Partial: mentioned on combined page | High |
| tile and grout cleaning Draper UT | Transactional/local | NEW /tile-and-grout-cleaning | Partial: combined page; no city | High |
| hardwood floor cleaning Sandy UT | Transactional/local | NEW /hardwood-floor-cleaning | Partial: combined page | Medium |
| water damage carpet drying Sandy UT | Transactional/emergency | NEW /water-damage-carpet-drying | Partial: one service line on /carpet-cleaning | High |
| flood carpet extraction Salt Lake County | Transactional/emergency | NEW /water-damage-carpet-drying | Partial | Medium |
| carpet stretching and repair Sandy UT | Transactional/local | NEW /carpet-stretching-repair | Partial: one service line | Medium |
| pet odor carpet cleaning Midvale UT | Transactional/problem | NEW /pet-odor-stain-removal | Partial: odor/stain on /carpet-cleaning, thin | Medium |
| carpet stain removal Utah | Commercial/problem | NEW /pet-odor-stain-removal | Partial | Low |
| carpet protection Scotchgard Utah | Commercial | https://www.extratouchcleaningspecialist.com/carpet-cleaning | Partial: service listed, no detail | Low |
| how much does carpet cleaning cost Utah | Informational/commercial | NEW /carpet-cleaning-cost-utah (TO CONFIRM pricing) | None: no pricing guidance on site | High |
| is air duct cleaning worth it | Informational | NEW blog/guide /air-duct-cleaning-worth-it | None | Medium |
| how often clean dryer vent | Informational | NEW guide /dryer-vent-cleaning#faq | None | Medium |
| carpet cleaning reviews Sandy UT | Commercial | /reviews | Partial: /reviews 175 words; no Review schema | Medium |
| Extra Touch Cleaning Specialist | Navigational/brand | https://www.extratouchcleaningspecialist.com/ | Strong brand n-gram coverage; home title lacks service/city | Low |
| carpet cleaning vs steam cleaning Utah | Informational/commercial | NEW guide /carpet-cleaning-methods | None | Low |
| Sandy UT cleaning service areas (Alta, Bell Canyon, White City) | Local | NEW /service-areas | None: areas in homepage text only | Medium |

## PAA / Questions

WebSearch question-mining fallback (live Google PAA boxes not exposed; derived from SERP titles, directory cost pages, advice articles)

- How much does carpet cleaning cost in Sandy/Utah? (SERP: Angi/HomeAdvisor/Thumbtack cost pages (inferred_question)) -> NEW /carpet-cleaning-cost-utah
- How much does air duct cleaning cost in Sandy UT? (SERP: Angi/HomeYou cost pages) -> NEW /air-duct-cleaning
- Is air duct cleaning worth it? (SERP: Angi, NerdWallet, CBS (inferred_question)) -> NEW guide
- How often should you clean your dryer vent? (SERP: Angi, Thumbtack, AOL) -> NEW /dryer-vent-cleaning
- How long does carpet take to dry after cleaning? (Competitor claim (Oxi Fresh one-hour dry claim); inferred) -> /carpet-cleaning
- How long does it take to dry carpet after water damage? (SERP: SLC carpet drying pages (2-5 days claim)) -> NEW /water-damage-carpet-drying
- Does homeowners insurance cover flooded carpet? (SERP: restoration pages (coverage depends on policy)) -> NEW /water-damage-carpet-drying
- How do you remove pet urine odor from carpet? (SERP: COIT, Chem-Dry, My Shiny Rhino) -> NEW /pet-odor-stain-removal
- Can carpet be re-stretched and how much does it cost? (SERP: HomeAdvisor Sandy carpet repair) -> NEW /carpet-stretching-repair
- How do you clean grout and does it need sealing? (SERP: Oxi Fresh Draper, tile quotes) -> NEW /tile-and-grout-cleaning
- Do you clean hardwood floors in Cottonwood Heights? (SERP: hardwood Cottonwood Heights results) -> NEW /hardwood-floor-cleaning
- Is the cleaner licensed, insured and NADCA certified? (SERP: SERVPRO/Sanitair/Crystal Clean Vents) -> /about-us (TO CONFIRM credentials)

## Competitor Snapshot

Organic local-pack/organic results seen in WebSearch for 'carpet cleaning Sandy UT', 'air duct cleaning Sandy Utah', 'tile and grout cleaning Draper UT'. Detail based on search snippets only; competitor pages not deeply crawled.

- Oxi Fresh Carpet Cleaning (Sandy) (https://www.oxifresh.com/locations/ut/sandy-carpet-cleaning/reviews/?pageid=1): Separate pages for Sandy carpet, commercial, steam, hardwood, tile/grout (also Draper, Cottonwood Heights); shows 4.7 stars/86 reviews and zip codes served; own review page. Franchise brand.
- Crystal Clean Vents (https://randy-gilbert-3s8p.squarespace.com/air-duct-cleaning-sandy-utah): Dedicated 'air duct cleaning in Sandy, Utah' page; claims since 1999, free inspection, vacuum truck (self-reported).
- SERVPRO of Sandy (https://www.servpro.com/locations/ut/servpro-of-sandy/services/cleaning/specialty/hvac-air-duct-cleaning): Per-service pages (air duct, water damage); cites NADCA standards; 24/7 emergency positioning. Franchise brand.

| Dimension | Site | Oxi Fresh | Crystal Clean Vents | SERVPRO of Sandy |
|---|---|---|---|---|
| Service-specific landing pages | 2 service pages (/carpet-cleaning, /floor-and-vent-cleaning) | Separate page per service and city | Dedicated duct page with city | Separate pages per service |
| City/service-area pages | None; areas listed on homepage | City pages (Sandy, Draper, Cottonwood Heights) with zip codes | City-named page | Location-based pages |
| Reviews shown | /reviews page, 175 words; no review schema | Star average and count, review page | Not confirmed | Not confirmed |
| Credentials/trust | None stated; yahoo.com email | Brand + ratings | Since 1999, free inspection (claimed) | NADCA standards, 24/7 |
| Content depth/FAQs/pricing | 175-359 words/page; no pricing or FAQ | Per-service pages, protectant detail, dry-time claim | Process explanation | Process explanation |
| Schema | Homepage JSON-LD only, no areaServed/sameAs | Not verified | Not verified | Not verified |

## Content Gap Matrix

| Topic | Competitors | Site coverage | Recommendation |
|---|---|---|---|
| Dedicated air duct cleaning page (Sandy) | Crystal Clean Vents, SERVPRO of Sandy, Sanitair | Combined page only | Split /air-duct-cleaning with process, cost range (TO CONFIRM), FAQs, Service schema |
| Dryer vent cleaning | Angi/Thumbtack guides; local duct firms | Mention only | /dryer-vent-cleaning with annual-cleaning FAQ |
| City/service-area pages (Draper, Midvale, Cottonwood Heights, South Jordan) | Oxi Fresh | None | Unique city pages with local detail, avoid doorway duplicates; add /service-areas hub |
| Water damage carpet drying / flood | SERVPRO, PuroClean, ServiceMaster | One line | /water-damage-carpet-drying with process, timelines, insurance FAQ |
| Tile and grout cleaning | Oxi Fresh (Draper, Cottonwood Heights) | Combined page | /tile-and-grout-cleaning |
| Hardwood floor cleaning | Oxi Fresh, ServiceMaster | Combined page | /hardwood-floor-cleaning |
| Pet odor and stain removal | Chem-Dry, COIT, My Shiny Rhino | Thin | /pet-odor-stain-removal |
| Carpet stretching and repair | Local flooring pros, A Spotless Carpet Cleaning | One line | /carpet-stretching-repair |
| Pricing/cost guidance | Angi, HomeAdvisor, Thumbtack, My Shiny Rhino | None | Cost guide or 'starting at' info (TO CONFIRM prices) |
| Review proof and credentials | Oxi Fresh, SERVPRO | Thin /reviews, no schema | Expand /reviews, add aggregate rating from real reviews, license/insurance details (TO CONFIRM) |