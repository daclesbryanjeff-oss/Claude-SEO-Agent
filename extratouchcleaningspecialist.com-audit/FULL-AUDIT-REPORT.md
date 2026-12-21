# SEO Audit: extratouchcleaningspecialist.com

**Date:** 2026-12-21 · **URL:** https://www.extratouchcleaningspecialist.com/ · **Business type:** Local service-area business: carpet, floor, tile and vent cleaning, Sandy, UT and the south Salt Lake Valley

## 1. Executive Verdict

**SEO Health Score: 57/100**

The website is technically sound, secure and quick to load on computers, with clear contact details and online booking. Its main weakness is size: five short pages can't compete with competitors that have a page for every service and town. The quickest gains are fixing the broken menu link, the typos and the mismatched hours claim, and rewriting titles to say what the business does and where. After that, the biggest growth comes from dedicated service and town pages, a complete Google Business Profile and more reviews.

**Top blockers**

1. Very thin site: only 5 pages of 175-359 words; services are short paragraphs on two pages and the 12 service areas are a plain list, so there is nothing for most 'service + town' searches to rank (content, on-page, sxo, cluster)
2. The business did not appear in any of 6 test searches; Angi, HomeAdvisor, Oxi Fresh, Stanley Steemer and SERVPRO dominate (geo, cluster)
3. Broken homepage link: 'Floor & Vent Cleaning' goes to /house-cleaning, a 404 page (technical, agentic, content)
4. Mixed signals: '24HR water damage' and 'around the clock' claims vs posted hours Mon-Fri 10-4; four name variants; empty 'License #' in the footer (content, local)
5. Weak trust signals: no owner name, no founding year, no licence/insurance/certifications, Yahoo email (content, local, sxo)
6. Titles and H1s don't mention the service or Sandy, UT; 'Flloor' typo; two pages have duplicate H1s (on-page)
7. Slow on phones: throttled lab mobile LCP 6.5s on the homepage because of a large PNG hero image (performance, images)

**Quick wins (this week)**

- Fix the homepage 'Floor & Vent Cleaning' link: it points to /house-cleaning (404); change it to /floor-and-vent-cleaning
- Make hours and emergency claims match: either show real 24-hour water-damage availability (with an after-hours number) or remove '24HR' / 'around the clock' wording
- Fix copy defects: 'Flloor' in the /floor-and-vent-cleaning title, 'n  eeds' in a homepage heading, 'house cleaning' wording on the floor page, duplicate Tile & Grout tile, empty 'License #' in the footer, empty 'Our Mission' heading
- Apply title/description rewrites (fixes/04-titles-and-descriptions.csv) and make each page have exactly one H1 that names the service and Sandy, UT
- Check the apex domain https://extratouchcleaningspecialist.com/ (no www) from a normal browser; if it shows a certificate error, add the apex to the Duda SSL certificate and 301 it to https://www.
- Confirm the /reviews page shows reviews in a normal browser (widget was blocked in the audit sandbox)

## 2. Coverage & Data Limitations

| Item | Value |
|---|---|
| Pages crawled / HTML pages | 6 / 5 (crawl complete) |
| Sitemap URLs | 5 |
| Data sources used | Playwright render (system, via proxy), curl header checks, page_checks.py --file, content_quality.py, metadata_template.py, keyword_discover.py, Playwright lab CWV approximation, WebSearch |
| Unavailable | GSC, GA4, CrUX, PageSpeed Insights (keyless quota 429), DataForSEO, Moz/Bing backlinks, Common Crawl, Lighthouse, transport_check.py (no local DNS), HTTP->HTTPS and apex redirect tests, Housecall Pro booking/review widgets (blocked hosts) |

- Audit ran in a cloud sandbox without local DNS: bundled claude-seo fetch/render/crawl/transport scripts could not run; the corpus was built with system Playwright and curl through the session HTTPS proxy.
- Pages were rendered with system Playwright, whose default launch runs Chromium without its sandbox on this container.
- Housecall Pro (booking and likely reviews widget), Duda runtime, Google Tag Manager, CloudFront and Mapbox hosts were blocked: the /reviews widget content could not be seen and real-world script cost is likely higher than measured.
- No Core Web Vitals field data (no CrUX/GSC; PSI keyless quota 429). Performance figures are a Playwright lab approximation.
- No GSC/GA4 data: visibility is inferred from WebSearch; keyword volumes and difficulty are null by design.
- The apex domain (no www) TLS failure could not be confirmed from a normal network.
- Off-site facts (GBP, Yelp, Facebook, licence) could not be verified; possible look-alike businesses exist.
- Backlink profile not assessed.
- Local SEO, SXO, Visual/Mobile, Agentic and Sitemap results are supplementary and not part of the weighted health score.

## 3. Weighted Score Breakdown

| Category | Weight | Score | Weighted | Top takeaway |
|---|---|---|---|---|
| Technical SEO | 22% | 70 | 15.4 | Broken internal link: homepage 'Floor & Vent Cleaning' card links to /house-cleaning (404) |
| Content Quality | 23% | 48 | 11.0 | Claimed 24-hour service contradicts posted hours |
| On-Page SEO | 20% | 58 | 11.6 | Titles lack service + city keywords |
| Schema / Structured Data | 10% | 48 | 4.8 | Homepage business node uses non-standard @context and weak @id |
| Performance (CWV) | 10% | 62 | 6.2 | Mobile LCP exceeds 2.5s in throttled lab (home 6.5s, carpet 5.3s, reviews 3.9s) |
| AI Search Readiness | 10% | 42 | 4.2 | Brand not surfaced by search/AI-proxy queries |
| Images | 5% | 72 | 3.6 | 13 gallery/CTA links have the anchor text 'Button' and all point to the homepage |
| **Total** | 100% |  | **57** |  |

Supplementary (not weighted): Local SEO **not scored**, SXO **not scored**, Visual/Mobile **not scored**, Sitemap **75**, Agentic **not measured**.

## 4. Keyword Opportunities & Questions

_Data source: WebSearch. Qualitative only; WebSearch SERP review of local carpet/duct/tile/hardwood queries. No measured volume, difficulty, CPC or position (no GSC/DataForSEO). Autocomplete not used. Volumes, difficulty and positions are unmeasured (null)._

| Keyword | Intent | Opportunity | Action | Target URL |
|---|---|---|---|---|
| carpet cleaning Sandy UT | Transactional/local | High | Partial: city only in homepage H2; /carpet-cleaning lacks city in title/H1 (verify) | /carpet-cleaning |
| carpet cleaning Draper UT | Transactional/local | High | None (city name listed on homepage only) | NEW /carpet-cleaning-draper-ut |
| carpet cleaning Midvale UT | Transactional/local | High | None | NEW /carpet-cleaning-midvale-ut |
| carpet cleaning Cottonwood Heights UT | Transactional/local | High | None | NEW /carpet-cleaning-cottonwood-heights-ut |
| carpet cleaning South Jordan UT | Transactional/local | Medium | None (not in listed service areas; TO CONFIRM service) | NEW /carpet-cleaning-south-jordan-ut |
| carpet cleaning near me | Transactional/local | Medium | Weak: no LocalBusiness areaServed or city-bearing title | / |
| air duct cleaning Sandy UT | Transactional/local | High | Partial: combined page, not a dedicated air duct page | /floor-and-vent-cleaning |
| dryer vent cleaning Sandy UT | Transactional/local | High | Partial: mentioned on combined page | NEW /dryer-vent-cleaning |
| tile and grout cleaning Draper UT | Transactional/local | High | Partial: combined page; no city | NEW /tile-and-grout-cleaning |
| hardwood floor cleaning Sandy UT | Transactional/local | Medium | Partial: combined page | NEW /hardwood-floor-cleaning |
| water damage carpet drying Sandy UT | Transactional/emergency | High | Partial: one service line on /carpet-cleaning | NEW /water-damage-carpet-drying |
| flood carpet extraction Salt Lake County | Transactional/emergency | Medium | Partial | NEW /water-damage-carpet-drying |
| carpet stretching and repair Sandy UT | Transactional/local | Medium | Partial: one service line | NEW /carpet-stretching-repair |
| pet odor carpet cleaning Midvale UT | Transactional/problem | Medium | Partial: odor/stain on /carpet-cleaning, thin | NEW /pet-odor-stain-removal |
| carpet stain removal Utah | Commercial/problem | Low | Partial | NEW /pet-odor-stain-removal |
| carpet protection Scotchgard Utah | Commercial | Low | Partial: service listed, no detail | /carpet-cleaning |
| how much does carpet cleaning cost Utah | Informational/commercial | High | None: no pricing guidance on site | NEW /carpet-cleaning-cost-utah (TO CONFIRM pricing) |
| is air duct cleaning worth it | Informational | Medium | None | NEW blog/guide /air-duct-cleaning-worth-it |
| how often clean dryer vent | Informational | Medium | None | NEW guide /dryer-vent-cleaning#faq |
| carpet cleaning reviews Sandy UT | Commercial | Medium | Partial: /reviews 175 words; no Review schema | /reviews |
| Extra Touch Cleaning Specialist | Navigational/brand | Low | Strong brand n-gram coverage; home title lacks service/city | / |
| carpet cleaning vs steam cleaning Utah | Informational/commercial | Low | None | NEW guide /carpet-cleaning-methods |
| Sandy UT cleaning service areas (Alta, Bell Canyon, White City) | Local | Medium | None: areas in homepage text only | NEW /service-areas |

_Questions: WebSearch question-mining fallback (live Google PAA boxes not exposed; derived from SERP titles, directory cost pages, advice articles)_

| Question | Source | Target |
|---|---|---|
| How much does carpet cleaning cost in Sandy/Utah? | SERP: Angi/HomeAdvisor/Thumbtack cost pages (inferred_question) | NEW /carpet-cleaning-cost-utah |
| How much does air duct cleaning cost in Sandy UT? | SERP: Angi/HomeYou cost pages | NEW /air-duct-cleaning |
| Is air duct cleaning worth it? | SERP: Angi, NerdWallet, CBS (inferred_question) | NEW guide |
| How often should you clean your dryer vent? | SERP: Angi, Thumbtack, AOL | NEW /dryer-vent-cleaning |
| How long does carpet take to dry after cleaning? | Competitor claim (Oxi Fresh one-hour dry claim); inferred | /carpet-cleaning |
| How long does it take to dry carpet after water damage? | SERP: SLC carpet drying pages (2-5 days claim) | NEW /water-damage-carpet-drying |
| Does homeowners insurance cover flooded carpet? | SERP: restoration pages (coverage depends on policy) | NEW /water-damage-carpet-drying |
| How do you remove pet urine odor from carpet? | SERP: COIT, Chem-Dry, My Shiny Rhino | NEW /pet-odor-stain-removal |
| Can carpet be re-stretched and how much does it cost? | SERP: HomeAdvisor Sandy carpet repair | NEW /carpet-stretching-repair |
| How do you clean grout and does it need sealing? | SERP: Oxi Fresh Draper, tile quotes | NEW /tile-and-grout-cleaning |
| Do you clean hardwood floors in Cottonwood Heights? | SERP: hardwood Cottonwood Heights results | NEW /hardwood-floor-cleaning |
| Is the cleaner licensed, insured and NADCA certified? | SERP: SERVPRO/Sanitair/Crystal Clean Vents | /about-us (TO CONFIRM credentials) |

## 5. Competitor Snapshot & Content Gaps

_Selection: Organic local-pack/organic results seen in WebSearch for 'carpet cleaning Sandy UT', 'air duct cleaning Sandy Utah', 'tile and grout cleaning Draper UT'. Detail based on search snippets only; competitor pages not deeply crawled._

Competitors: Oxi Fresh Carpet Cleaning (Sandy), Crystal Clean Vents, SERVPRO of Sandy

| Dimension | This site | Oxi Fresh | Crystal Clean Vents | SERVPRO of Sandy |
|---|---|---|---|---|
| Service-specific landing pages | 2 service pages (/carpet-cleaning, /floor-and-vent-cleaning) | Separate page per service and city | Dedicated duct page with city | Separate pages per service |
| City/service-area pages | None; areas listed on homepage | City pages (Sandy, Draper, Cottonwood Heights) with zip codes | City-named page | Location-based pages |
| Reviews shown | /reviews page, 175 words; no review schema | Star average and count, review page | Not confirmed | Not confirmed |
| Credentials/trust | None stated; yahoo.com email | Brand + ratings | Since 1999, free inspection (claimed) | NADCA standards, 24/7 |
| Content depth/FAQs/pricing | 175-359 words/page; no pricing or FAQ | Per-service pages, protectant detail, dry-time claim | Process explanation | Process explanation |
| Schema | Homepage JSON-LD only, no areaServed/sameAs | Not verified | Not verified | Not verified |

| Gap | Competitors covering it | Site today | Recommendation |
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

## 6. AI Search & Agentic Readiness

AI crawlers are fully allowed (robots.txt Content-Signal search/ai-input/ai-train = yes) and pages are server-rendered. A Duda-generated llms.txt exists but has no business facts. The brand did not surface in 6 search-proxy queries; there is no sameAs/off-site entity linking and little citable, question-answering content.

AI readiness score **42** · agentic Not measured (Lighthouse unavailable); 6/9 offline agent-readiness checks pass · llms.txt: Present, Duda auto-generated, 5 links, no phone/address/areas


### Search & Entity Grounding Check (WebSearch Proxy)
Tested 2026-12-21, recheck 2027-01-20. _Point-in-time; search and LLM answers vary by model, session and location. WebSearch results are a proxy, not real assistant outputs._

| Query | Brand mentioned | Site cited | Sources seen |
|---|---|---|---|
| Extra Touch Cleaning Specialist Sandy UT | No | No | thumbtack.com, bbb.org, maidpro.com, angi.com, homeadvisor.com |
| "Extra Touch Cleaning" Sandy Utah 801-674-9509 OR yelp OR facebook | No | No | bbb.org (That Extra Touch Cleaning Services, Cheyenne WY), homeadvisor.com (Extra Touch Carpet Care), angi.com |
| carpet cleaning Sandy UT | No | No | angi.com, thumbtack.com, homeadvisor.com, oxifresh.com, stanleysteemer.com |
| dryer vent cleaning Sandy Utah | No | No | angi.com, bbb.org, dryerventwizard.com, homeadvisor.com, sanitairllc.com |
| tile and grout cleaning Draper UT | No | No | bbb.org, oxifresh.com, homeadvisor.com, angi.com, thumbtack.com |
| best carpet cleaner Sandy Utah reviews | No | No | oxifresh.com, angi.com, homeadvisor.com, expertise.com, thumbtack.com |

### Off-Site Entity Consistency
Canonical name: **Extra Touch Cleaning Specialist** · variants: Extra Touch Cleaning (homepage title), Extra Touch (page titles), Extra Touch Carpet Care (HomeAdvisor listing, relation unverified)

| Platform | Name | Phone | Address | Notes |
|---|---|---|---|---|
| Website | Extra Touch Cleaning Specialist | (801) 674-9509 | 440 E 11000 S, Sandy, UT 84070 (JSON-LD) | Hours Mon-Fri 10-4. No sameAs. |
| Google Maps | Extra Touch Cleaning Specialist (from URL) | not seen | not seen | Linked from site; not retrievable in search snippets; unverified. |
| Facebook | not seen | not seen | not seen | Linked from site; not in snippets; unverified. |
| Yelp | not seen | not seen | not seen | Linked from site; not in snippets; unverified. |
| HomeAdvisor | Extra Touch Carpet Care | not seen | not seen | Snippet: carpet and duct/vent cleaning; mixed reviews; location and relation to this business unverified. |
| BBB | That Extra Touch Cleaning Services | not seen | Cheyenne, WY | Likely unrelated business; no Sandy UT BBB profile seen. |
| Angi / Nextdoor / Thumbtack | not found |  |  | No listing found in search. |

**Fact contradictions:**
- No hard contradictions confirmed (profiles not readable). Risks: name variants (Extra Touch Cleaning / Extra Touch / Extra Touch Carpet Care); JSON-LD phone unformatted; About page says 'nearly a decade' with no year; footer licence blank.

## 7. Top Copy-Paste Fixes

**1. Fix the broken homepage link.** In Duda, open the homepage and click the **Floor & Vent Cleaning** card or button. Change its link from `/house-cleaning` to the **Floor and Vent Cleaning** page (`/floor-and-vent-cleaning`), then publish.

**2. Correct the title typo and add the service and city to every title.** These rows come from `fixes/04-titles-and-descriptions.csv`:

| Page | New title |
|---|---|
| / | Carpet Cleaning in Sandy, UT \| Extra Touch Cleaning |
| /carpet-cleaning | Carpet Cleaning Sandy UT \| Stains, Odors, Flood Damage |
| /floor-and-vent-cleaning | Tile, Hardwood & Air Duct Cleaning in Sandy, UT |

**3. Give each page one heading that names the service and town.** For example, change the homepage H1 to "Carpet, Tile & Vent Cleaning in Sandy, UT". On /carpet-cleaning and /floor-and-vent-cleaning, change the second "Experience the Extra Touch" from H1 to H2.

**4. Make the hours match the claims.** Either remove "24HR Water Damage" and "around the clock", or show the real after-hours number and update the posted hours. Footer, schema, Google Business Profile and copy should all say the same thing.

**5. Replace the site-wide schema** with `fixes/01-organization-schema.jsonld`. It adds the service areas, profile links and a properly formatted phone number. Check the sameAs links first.

## 8. Category Findings

### Technical SEO (70/100)

**What works:** All 5 sitemap URLs return 200 with self-referencing canonicals and no robots meta noindex (crawl-summary.json).; Server-rendered: raw vs rendered HTML near-identical (e.g. home raw 240,850B vs rendered 231,340B; same H1 counts; JSON-LD in raw HTML).; HTTPS with HSTS (max-age=31536000; preload) and X-Content-Type-Options nosniff on www (curl -I).; viewport 'initial-scale=1, minimum-scale=1, maximum-scale=5, viewport-fit=cover' (zoom allowed) and lang=en on all pages.; robots.txt allows all crawling and declares sitemap; 404 returns a true HTTP 404.; Hero image preloaded with fetchpriority=high; prerender speculation rules present.; Valid urlset XML at /sitemap.xml returns 200, declared in robots.txt.; 5 URLs, all on https://www host, all returned 200 and canonical-match in crawl; no noindex/redirected/404 URLs listed.

- **[High] Broken internal link: homepage 'Floor & Vent Cleaning' card links to /house-cleaning (404)**: home.html contains <a href=/house-cleaning> text 'Floor & Vent Cleaning'; curl -I returns HTTP/2 404 (Duda dmPageNotFound, canonical /dmPageNotFound). The real page is /floor-and-vent-cleaning. Users and crawlers hit a dead end from a primary service card.
  - *Fix:* In Duda editor, re-point that button/image link to /floor-and-vent-cleaning. Optionally add a 301 /house-cleaning -> /floor-and-vent-cleaning in Duda redirects. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* curl -sI https://www.extratouchcleaningspecialist.com/house-cleaning returns 404 now; after fix, no href=/house-cleaning in home HTML.
- **[High] Apex domain extratouchcleaningspecialist.com fails TLS handshake (TO VERIFY)**: curl through the proxy to https://extratouchcleaningspecialist.com/ ends with 'TLS alert, unrecognized name (624)' - the alert is returned by the remote edge during SNI (the proxy only tunnels CONNECT), which suggests no certificate/vhost for the apex name. Not confirmed from a normal network; plain http:// untestable here. If real, anyone typing or linking the bare domain gets a security error and loses link equity.
  - *Fix:* From a normal browser/network test https://extratouchcleaningspecialist.com and http://extratouchcleaningspecialist.com. If it fails, in Duda > Domain settings add the apex, enable SSL for it, and set 301 apex -> https://www. Also fix DNS (A/ALIAS for apex) at the registrar. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* Run: curl -sIL https://extratouchcleaningspecialist.com/ and expect 301 to https://www.extratouchcleaningspecialist.com/ with valid cert.
- **[High] Coverage gap: no service/location pages to list**: Business serves 12 areas and 12+ service types but sitemap/site has only 5 URLs; missing: individual service pages (stain removal, flood restoration, tile & grout, air duct/dryer vent, hardwood, carpet stretching/repair), city pages (Sandy, Draper, Midvale, Cottonwood Heights), FAQ, contact page, privacy/terms.
  - *Fix:* Create the pages and add to sitemap (Duda auto-adds). · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* sitemap URL count.
- **[Medium] Structured data only on homepage; thin LocalBusiness markup**: Only home has JSON-LD (WebSite + HomeAndConstructionBusiness); other 4 pages none. No areaServed, sameAs (Facebook/Yelp/Google Maps links exist), no Service nodes, telephone unformatted '8016749509'. Delegated detail to schema audit.
  - *Fix:* Add LocalBusiness subtype with areaServed (Sandy, Draper, Midvale, Cottonwood Heights...), sameAs, E.164 telephone, and Service JSON-LD on service pages via Duda custom code. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Rich Results Test / grep ld+json on each page.
- **[Medium] og:image host typo on /floor-and-vent-cleaning**: og:image is https://lirp.cdn-website.com/... (extra 'l') vs irp.cdn-website.com on other pages; social previews for that page likely have no image. Seen in pages/floor_and_vent_cleaning.raw.html.
  - *Fix:* Re-set the page's social image in Duda SEO settings so it uses irp.cdn-website.com. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Open og:image URL for the page; expect 200 image.
- **[Medium] Images lack width/height; first content image lazy-loaded; links without accessible text**: page_checks.py --file on each raw page: images-missing-dimensions (all 5), first-image-lazy-loaded (home), links-without-text (all 5), wide-dom-node (4 pages). 24 gallery images on home have no w/h attributes; the page is ~230KB HTML. CWV not measured (PSI not available).
  - *Fix:* Set width/height on gallery images, eager-load the first above-the-fold content image, give icon/logo/phone/mail links aria-labels. Re-test with PSI from a normal network. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Run PSI/Lighthouse mobile on home; check CLS and LCP.
- **[Medium] lastmod stale (2024-09-11 / 2024-12-11)**: lastmod values are over 2 years old as of 2026-12-21 (about-us, reviews: 2024-09-11; home, carpet, floor: 2024-12-11). Suggests no content updates; weak freshness signal.
  - *Fix:* Update content and let Duda refresh lastmod; do not fake dates. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Re-read sitemap.xml after edits.
- **[Low] Only HSTS and nosniff security headers present**: home.headers shows no Content-Security-Policy, X-Frame-Options/frame-ancestors, Referrer-Policy or Permissions-Policy. Platform-managed (Duda), so limited control; not a ranking factor.
  - *Fix:* Request via Duda support if available; otherwise accept. Low priority. · *Effort:* Medium · *Surface:* Hosting/DNS
  - *Verify:* curl -sI homepage and look for referrer-policy / x-frame-options.
- **[Low] 404 page returns descriptive homepage-like title/description and og tags**: /house-cleaning 404 body serves title 'Extra Touch Cleaning Specialist | Cleaning Services' and a 'Welcome to the homepage' description; status code is correct (404) and canonical /dmPageNotFound.
  - *Fix:* Acceptable (true 404). Optionally customise the Duda 404 with links to services and phone. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* curl -I a random path returns 404.
- **[Low] priority 1.0 on every URL and changefreq=monthly**: All five <priority> 1.0; Google ignores priority/changefreq, so no impact but no differentiation.
  - *Fix:* Ignore or let Duda defaults stand. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* n/a
- **[Low] Homepage <loc> lacks trailing slash**: Sitemap lists https://www.extratouchcleaningspecialist.com while canonical/links use .../ ; equivalent for root path, harmless.
  - *Fix:* None. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* n/a
- **[Info] Sitemap/robots OK but robots.txt has stray content-signal and no AI-bot policy decision**: robots.txt: 'Content-Signal: search=yes, ai-input=yes, ai-train=yes' under User-agent: *, no Disallow. Permits AI training; confirm this is intentional. llms.txt auto-generated lists 5 pages.
  - *Fix:* Decide on ai-train preference with the owner; no SEO impact either way. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Review robots.txt in Duda.
- **[Info] Cache-Control no-cache, must-revalidate on HTML**: home.headers; platform default (d-cache: from-cache indicates edge cache). Not a ranking issue.
  - *Fix:* None required. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* n/a
- **[Info] sitemap_index.xml in raw/ and llms.txt are platform-generated**: llms.txt lists same 5 pages with descriptions (Duda auto). No image sitemap; not needed.
  - *Fix:* None. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* n/a

### Content Quality (48/100)

**What works:** Consistent phone (801) 674-9509, email and hours across all 5 pages and footer; Clear 'family-owned and operated' positioning and Sandy, UT focus; Unique titles and descriptions per page; no templated metadata (metadata_template.py site_risk none/low); content_quality.py: 0 filler, 0 AI-pattern hits on all 5 pages (advisory only); Clear service taxonomy in nav and obvious Call / Chat / Book Online CTAs

- **[High] Claimed 24-hour service contradicts posted hours**: /carpet-cleaning says '24HR Water Damage Carpet Cleanup' and 'available around the clock'; footer and schema state Mon-Fri 10:00-4:00, Sat-Sun Closed. No emergency phone/after-hours instructions.
  - *Fix:* State how emergency calls are handled (TO CONFIRM with owner) or remove '24HR/around the clock'. Add after-hours line to footer/service section. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Owner confirms real after-hours availability
- **[High] Thin, anchor-only service coverage**: Each sub-service is one 40-90 word paragraph on /carpet-cleaning (298 words, 7 services) and /floor-and-vent-cleaning (338 words, 3 services). Header menu items (Stain Removal, Odor Elimination, etc.) appear to be in-page anchors, not their own pages. No process steps, what is included, equipment, drying time, pet/kid safety, or before/after proof. Copy is generic ('advanced techniques', 'professional-grade products') with no named methods.
  - *Fix:* Expand each sub-service to 300-500 words of specific content (see fixes/05-copy-and-offsite.md outlines); consider dedicated pages for water damage/flood, air duct and dryer vent, tile and grout, hardwood. Sub-pages need unique titles/H1s. · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* 
- **[High] No pricing approach, estimate process, or FAQs**: No page mentions price, estimate, minimum, free quote, payment methods, or booking steps beyond 'Book Online'. No FAQ content on any page.
  - *Fix:* Add 'How pricing works' block and FAQ per service (questions in fixes file; answers TO CONFIRM). · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* 
- **[High] Weak E-E-A-T: no named owner, no credentials, empty License field**: About page (297 words) says 'family-owned and operated' and 'for nearly a decade' (undated, no founding year) but names no owner, no photo, no bio. Footer shows 'License #' with no number on all pages. Terms IICRC, licensed, insured, certified, bonded appear nowhere in the corpus. Only contact email is yahoo.com. 'Our Mission' heading on About is empty.
  - *Fix:* Add owner name/photo/bio, years in business (specific year), license number if one applies (else remove the empty 'License #' label), certifications and insurance only if true (TO CONFIRM). Consider a domain-based email. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Owner supplies licences/certs/insurance proof
- **[Medium] TO VERIFY: Reviews page has no review text in the rendered corpus**: /reviews = 175 words: H1 'Read Our Customer Reviews' plus footer; no testimonial text, ratings or names. Reviews likely load via a Housecall Pro widget (host api.housecallpro.com was blocked during render), so absence may be a sandbox artefact. Page source also contains the widget error string 'Reviews widget cannot find linked organization'. TO VERIFY: the /reviews page HTML contains two lazy-loaded Duda custom widgets (data-widget-id 7a6f5153... and b2f668c4..., config rows=4) and Housecall Pro/Yelp/Google references, but no review text. The widget script host was blocked in the audit sandbox, so reviews probably do display for real visitors. Check in a normal browser; if reviews show, the remaining issue is only that they are injected by JavaScript and are not crawlable text.
  - *Fix:* Check the live page in a browser. If widget fails, add static quotes (with permission) plus links to Google/Yelp/Facebook profiles; add Review/AggregateRating markup only if ratings are real and visible. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Open /reviews in Chrome/Safari on a normal network; confirm review cards render. Then View Source / Google's URL Inspection rendered HTML to see whether review text is in the indexed HTML.
- **[Medium] Broken Floor & Vent link and empty gallery anchors**: Homepage 'Floor & Vent Cleaning' links to /house-cleaning (404). 'See our work' gallery has 13 links with text 'Button' and no captions, so photos have no context (job type, location, before/after).
  - *Fix:* Repoint link to /floor-and-vent-cleaning; caption gallery images with service and neighborhood. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* 
- **[Medium] Typos and copy defects**: Title 'Flloor and Vent Cleaning Services | Extra Touch'; homepage H2 'All your Carpet Cleaning n  eeds' (stray space, split word); duplicated 'Tile & Grout Cleaning' tile in homepage service grid; homepage hero says 'Extra Touch Carpet Cleaning sets a new standard' (superlative, no proof); floor page closing says 'professional house cleaning service' (service not offered, matches stale /house-cleaning URL); 'addressing the aftermath of this year's holiday party' is date-bound seasonal copy; 'Flood Restoration' and 'Water Damage Carpet Clean' overlap in nav.
  - *Fix:* Fix typos, remove duplicate tile, replace 'house cleaning' wording, de-season copy. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* 
- **[Medium] Business name and positioning inconsistent**: Name appears as 'Extra Touch Cleaning Specialist' (footer, schema, H2), 'Extra Touch Cleaning' (home title), 'Extra Touch Carpet Cleaning' (home and carpet body), 'Extra Touch Carpet Cleaning Specialist' (carpet CTA), and 'Extra Touch'. Home title says 'Clean Home' / 'house cleaning' framing while services are carpet/floor/vent. H1 differs from H2 focus ('Discover the Extra Touch Difference' vs Carpet Cleaning in Sandy, UT).
  - *Fix:* Choose one legal/brand name (TO CONFIRM) and use it for title, H1 supporting text, schema name, footer, and off-site profiles; reserve 'Extra Touch' as short form only. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* 
- **[Medium] Service-area content is a bare list**: Homepage lists 12 areas (Sandy, Draper, Midvale, Cottonwood Heights, White City, Union, Alta, Willow Creek, Granite, Bell Canyon, Little Cottonwood, Eastridge) as plain items; no per-area copy, no link, no travel/limits statement. About says homes 'in Sandy, UT'. The list includes Alta, a ski-town area, and Little Cottonwood which is a canyon; confirm these are real service areas.
  - *Fix:* Confirm area list; add a service-area page or section for the main cities with specific services and local detail; keep the list consistent on About and in schema areaServed. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Owner confirms areas
- **[Low] Duplicate H1 and thin CTA variety**: /carpet-cleaning and /floor-and-vent-cleaning each have 2 H1s (page H1 + 'Experience the Extra Touch'). Every section ends in an identical 'Book Online' button; no inline phone CTA beside services.
  - *Fix:* Demote second H1 to H2; vary CTAs ('Get a carpet cleaning quote', 'Call (801) 674-9509'). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* 
- **[Low] Freshness signals absent**: No dates, no blog/news, no seasonal content; sitemap lastmod 2024-09-11 / 2024-12-11, over a year old at audit date 2026-12-21. 'Nearly a decade' has no anchor year.
  - *Fix:* Add occasional updates (seasonal tips, project posts) and a dated, specific tenure statement. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* 
- **[Low] Metadata: low-key issues, no bulk templating**: metadata_template.py: no templated metadata, no shared CTA; only /floor-and-vent-cleaning flagged brand-suffix-in-description (low). Home title and description have no service or city; home description lacks closing punctuation.
  - *Fix:* Rewrite per fixes file; candidate titles below. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* 

### On-Page SEO (58/100)

**What works:** Every page has unique title (42-52 chars) and meta description (130-160 chars); OG/Twitter tags present.; One H1 on home/about/reviews; all 38 images checked have alt text (home 26, others 3 each).; Nav anchors are descriptive ('Deep Carpet Cleaning', 'Tile and Grout Clean') with deep anchors to service sections.; Home H2 includes 'Carpet Cleaning needs in Sandy, UT' and an 'Areas we Serve' section naming 12 areas.

- **[High] Titles lack service + city keywords**: Home title 'Extra Touch Cleaning | Your Partner for a Clean Home' (52) has no service or city; reviews/about are brand-only. Only /carpet-cleaning has a service keyword and none have 'Sandy, UT'.
  - *Fix:* Apply fixes/04-titles-and-descriptions.csv (keyword+city led, <=60 chars). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Check <title> in each page's source.
- **[High] Typo in /floor-and-vent-cleaning title: 'Flloor'**: Title 'Flloor and Vent Cleaning Services | Extra Touch' (and og/twitter title).
  - *Fix:* Correct title; see CSV proposal. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* View source title.
- **[High] Thin content and no service/location pages**: Rendered word counts: home 359, floor 338, carpet 298, about 297, reviews 175 (<200 flagged thin-content). Every service (e.g. stain removal, flood restoration, tile & grout, air duct) is only a sub-section; no city pages despite 12 areas listed.
  - *Fix:* Expand each service to 500+ words with process, FAQs, what's included; build dedicated pages for top services and Sandy/Draper/Midvale/Cottonwood Heights. Add facts only the owner can confirm (TO CONFIRM). · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* Word count per page.
- **[Medium] Home meta description is 160 chars and generic; 404 reuses homepage-like description**: Home description is 160 chars (may truncate), no city/service. Reviews description 130 chars (short).
  - *Fix:* Replace with CSV descriptions (148-155 chars). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* len(meta description).
- **[Medium] Duplicate H1 'Experience the Extra Touch' on /carpet-cleaning and /floor-and-vent-cleaning**: Both pages have two H1s (crawl-summary h1 arrays; page_checks multiple-h1 Low); the second is a brand tagline in a footer/CTA block. Also heading-level-skip flagged.
  - *Fix:* Change second H1 to a styled div or H2; keep one keyword H1 per page. Consider H1 with city: 'Carpet Cleaning in Sandy, UT'. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* grep -c '<h1' per page = 1.
- **[Medium] Home H1 'Discover the Extra Touch Difference' has no keyword**: Keyword/city phrase appears only in an H2.
  - *Fix:* Make H1 'Carpet, Tile & Vent Cleaning in Sandy, UT' or similar. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* View H1.
- **[Medium] 13 gallery links with anchor text 'Button' all pointing to home**: crawl-summary home links: 13 anchors text 'Button' href=/ ('See our work'); meaningless anchors and self-links, wasted link equity. page_checks links-without-text flags additional icon links (phone/mail/logo).
  - *Fix:* Remove links from gallery images or point to /carpet-cleaning; set aria-labels on icon links. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Count anchors with text 'Button' = 0.
- **[Medium] Mis-targeted/ambiguous internal anchors**: Home links 'Floor & Vent Cleaning' to /house-cleaning (404); 'Tile & Grout Cleaning', 'Vent Cleaning' cards link to generic page without anchor; image captions used as anchor text ('A person is cleaning a rug with a machine.').
  - *Fix:* Link cards to the specific service sections or dedicated pages with descriptive anchors; give linked images short alt. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Review home anchor list.
- **[Medium] TO VERIFY: Reviews page only 175 words with no review content crawled/structured**: reviews page is a thin shell, likely a widget (blocked hosts in render). No Review/AggregateRating markup (do not add unless real). TO VERIFY: the /reviews page HTML contains two lazy-loaded Duda custom widgets (data-widget-id 7a6f5153... and b2f668c4..., config rows=4) and Housecall Pro/Yelp/Google references, but no review text. The widget script host was blocked in the audit sandbox, so reviews probably do display for real visitors. Check in a normal browser; if reviews show, the remaining issue is only that they are injected by JavaScript and are not crawlable text.
  - *Fix:* Display several real testimonials as HTML text with names/dates and link to Google/Yelp profiles. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Open /reviews in Chrome/Safari on a normal network; confirm review cards render. Then View Source / Google's URL Inspection rendered HTML to see whether review text is in the indexed HTML.
- **[Low] Image alt text is auto-captioned, generic, and not keyword-aware**: Alt examples: 'A vacuum cleaner is sitting on a dirty carpet in a living room.'; 'A blue dryer is sitting on a carpet in a room.' (flood restoration image). All present, but no service/location relevance; logo alt fine.
  - *Fix:* Rewrite alt for key images, e.g. 'Carpet stain removal in a Sandy, UT home' only if accurate (TO CONFIRM work location). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Review alt attributes.
- **[Low] Weak sharing metadata**: twitter:card=summary on all pages; same og:image for every page.
  - *Fix:* Use summary_large_image and unique images on service pages. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Social debugger.

### Schema / Structured Data (48/100)

**What works:** JSON-LD present on homepage (WebSite + business) with address, geo, email, hours; Valid JSON, absolute URLs, 24h times, name matches site; No deprecated types (no FAQPage/HowTo), no self-serving review markup

- **[Medium] Homepage business node uses non-standard @context and weak @id**: Business JSON-LD uses @context {"@vocab":"http://schema.org/"} (http, not https://schema.org) and @id equals bare URL https://www.extratouchcleaningspecialist.com (no fragment, collides with the WebSite/page URL). The WebSite and business nodes are separate unlinked blocks.
  - *Fix:* Replace with the @graph in fixes/01-organization-schema.jsonld (https context, #business/#website ids, publisher link). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* View source of / and confirm one @graph with https://schema.org context.
- **[Medium] Telephone not E.164**: telephone is "8016749509" (home.raw.html JSON-LD).
  - *Fix:* Use "+18016749509". · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Rich Results/Schema validator shows +1 format.
- **[Medium] Logo hosted on third-party S3 (housecall-attachments)**: logo URL is on housecall-attachments-production.s3.us-west-1.amazonaws.com, a host the business does not control; may change/break, 2020-era file (image_1587088350).
  - *Fix:* Upload logo to the Duda site (irp.cdn-website.com or own domain) and update logo URL. Fix file keeps the existing URL until then. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* HEAD request on new logo URL returns 200 image.
- **[Medium] Missing areaServed, sameAs, image, priceRange**: None present in homepage JSON-LD although homepage lists 12 served areas and links Facebook, Yelp, Google Maps.
  - *Fix:* areaServed and sameAs added in fix 01. image and priceRange omitted: no verified value (TO CONFIRM). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Validator shows areaServed and sameAs on the business node.
- **[Medium] No Service or BreadcrumbList on service pages**: jsonld arrays empty for /carpet-cleaning, /floor-and-vent-cleaning, /about-us, /reviews (crawl-summary.json; 0 ld+json in raw HTML).
  - *Fix:* Add Service + BreadcrumbList from fixes/02-page-schema.jsonld (split per page; each page should carry its own breadcrumb/service). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Each page source contains its JSON-LD; Rich Results Test passes breadcrumbs.
- **[Low] Type choice: HomeAndConstructionBusiness**: schema.org has no cleaning-specific LocalBusiness subtype; HomeAndConstructionBusiness is valid but generic.
  - *Fix:* Use LocalBusiness (as in fix 01) and describe services via Service nodes. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Validate type in validator.schema.org.
- **[Low] Missing Duda-generated hours check / sparse description**: Hours Mon-Fri 10:00-16:00 only; no description/image on business node.
  - *Fix:* Description added in fix 01 (derived from site copy). Add image URL once a business photo URL on own CDN is confirmed (TO CONFIRM). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Confirm hours with owner.
- **[Info] Review/AggregateRating: correctly absent, do not add**: /reviews page has no review markup. Self-serving LocalBusiness/Organization review markup is not eligible for Google review stars.
  - *Fix:* Do not mark up on-site testimonials as Review/AggregateRating on the business entity. Rating figures are not verified and are not included. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* No AggregateRating on business node.

### Performance (CWV) (62/100)

**What works:** Desktop lab LCP 0.46-0.72s, CLS <=0.05 on all pages (lab approximation); TTFB ~0.1-0.25s in lab; HTTP/2, brotli, HSTS, speculation-rules prerender; Hero preloaded with fetchpriority=high; gallery images lazy-loaded; Long-cache CDN assets; DOM 569-1016 elements; font-display:swap on most fonts

- **[High] Mobile LCP exceeds 2.5s in throttled lab (home 6.5s, carpet 5.3s, reviews 3.9s)**: Lab approximation (4x CPU, 150ms RTT, 1.6Mbps), not field data. LCP element is the hero PNG background in a Duda flex DIV on every page.
  - *Fix:* Replace hero with a compressed WebP/AVIF/JPEG (<100KB mobile), make it a real <img> or smaller preload; reduce above-fold weight. Confirm with PSI/CrUX when available. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Run PSI mobile on /, /carpet-cleaning, /reviews and compare LCP; check CrUX once traffic suffices
- **[High] Hero preload points at 1920w PNG, 6.45MB source**: link header preloads Extra+Touch+Cleaning+Specialist+(1)-1920w.png; curl -I content-length 6450011. Mobile lab LCP used the 543h variant (~140KB), so the preload is likely wasted bandwidth competing with the real LCP resource.
  - *Fix:* Re-upload the hero as an optimised image (<=300KB desktop); remove or correct the oversized preload in Duda settings. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* curl -sI the hero URL; DevTools Network on mobile emulation shows which hero file loads and whether preload is unused warning appears
- **[Medium] Images are PNG/JPEG with no modern formats; large PNGs and off-CDN logo**: Hero/service graphics are PNG; '(3)-2452h.png' 541KB; Housecall S3 logo PNG 180KB shown at ~180x98; gallery JPGs 40-90KB each at 640w.
  - *Fix:* Export service graphics as WebP/JPEG, resize the logo to its display size, host on the Duda CDN. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Re-check image weights in Network panel; target homepage <1MB mobile
- **[Medium] Render-blocking CSS and ~27 scripts incl. jQuery and Duda modules**: Server HTML has 27 script tags and multiple head stylesheets plus font CSS; 2-5 long tasks (165-497ms total) on mobile 4x CPU.
  - *Fix:* Remove unused widgets/sections, limit font families (5 loaded), avoid extra font weights. Platform limits deeper fixes. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Lighthouse 'Reduce unused JS/CSS' and TBT after changes
- **[Low] HTML served no-cache**: cache-control: no-cache, must-revalidate on documents (Duda default); d-cache from-cache and lab TTFB 0.1-0.25s so impact is small.
  - *Fix:* No action needed beyond monitoring TTFB. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* curl -sI page; TTFB <0.8s
- **[Info] Third-party Housecall Pro widget and Duda/GTM scripts unmeasured**: api.housecallpro.com, rtc.multiscreensite.com, static-cdn.dwhitelabel.com, GTM, cloudfront, Mapbox were blocked in the sandbox (limitation, not a site defect). Real mobile INP/LCP may be worse.
  - *Fix:* Test in PSI/WebPageTest from an unrestricted network; load booking widget on interaction if possible. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Run PSI and look at third-party summary
- **[Info] No field data obtained**: PSI returned 429 (daily quota). No CrUX.
  - *Fix:* Retry PSI with an API key; check Search Console Core Web Vitals report. · *Effort:* Low · *Surface:* Off-Site Accounts
  - *Verify:* Search Console > Core Web Vitals

### AI Search Readiness (42/100)

**What works:** robots.txt has no Disallow and Content-Signal search=yes, ai-input=yes, ai-train=yes; all AI search bots (OAI-SearchBot, Claude-SearchBot, PerplexityBot) are implicitly allowed; llms.txt present and well-formed (Duda auto-generated, 5 valid page links, accurate); Server-rendered Duda HTML; NAP and hours in footer and homepage JSON-LD; Consistent NAP: phone (801) 674-9509 identical across all pages; Service sub-sections on /carpet-cleaning and /floor-and-vent-cleaning are readable, self-contained blocks; Server-rendered HTML contains tel:/mailto: links (6/3 in home.raw.html); role=main and navigation landmarks present; robots.txt has Content-Signal search/ai-input/ai-train=yes, no Disallow

- **[High] Brand not surfaced by search/AI-proxy queries**: In 6 WebSearch queries (brand, category, use-case) the domain and the brand name never appeared; results were dominated by Angi, HomeAdvisor, BBB, Thumbtack, Oxi Fresh, Stanley Steemer, Expertise.com. Brand query returned a different business (That Extra Touch Cleaning Services, Cheyenne WY, BBB) and HomeAdvisor 'Extra Touch Carpet Care' (unverified relation).
  - *Fix:* Build off-site entity: claim/complete GBP, Yelp, Facebook, Angi, HomeAdvisor, BBB, Nextdoor with identical NAP and link to canonical www domain; collect reviews. Add sameAs to JSON-LD. · *Effort:* Medium · *Surface:* Off-Site Accounts
  - *Verify:* Re-run the same queries after 30 days; check recheck_date
- **[High] No sameAs, areaServed, Service schema; entity thin**: Homepage JSON-LD (WebSite + HomeAndConstructionBusiness) lacks sameAs, areaServed, hasOfferCatalog, aggregateRating-free review data; inner pages have no JSON-LD. Telephone is unformatted '8016749509'.
  - *Fix:* Add sameAs (Google Maps, Facebook, Yelp), areaServed (12 listed areas), Service nodes per page, E.164 telephone, and a stable @id. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Rich Results Test / schema validator on live HTML
- **[Medium] Low-depth, non-citable passages and no Q&A/FAQ**: Pages are 175-359 words; copy is generic marketing ('Say goodbye to dirt...'), with no process, drying time, pricing basis, equipment, or FAQ. Headings are not question-based; H1s duplicated on service pages; /floor-and-vent-cleaning title typo 'Flloor'.
  - *Fix:* Add 40-60 word direct answers per service and a FAQ (how long to dry, what areas, how to book, dryer vent frequency), with confirmed facts only. Fix duplicate H1 and typo. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Re-check extracted text for answer blocks
- **[Medium] Authority and trust signals missing**: No named owner/author, no founding year ('nearly a decade' only), blank 'License #' in footer, yahoo.com email, reviews page has only about 175 words in the rendered text, no dates, no linked review sources.
  - *Fix:* Name owner, state year founded, licence/insurance (TO CONFIRM), link to Google/Yelp reviews, add dates. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Footer shows licence number or removes label
- **[Medium] Off-site facts could not be verified; possible name collisions**: Facebook, Google Maps and Yelp URLs are linked from the site but did not appear in search snippets, so name/phone/hours there are unverified. HomeAdvisor 'Extra Touch Carpet Care' and BBB 'That Extra Touch Cleaning Services' (Cheyenne WY) are similar names of uncertain relation.
  - *Fix:* Owner to confirm which listings are theirs, claim them, and align naming; consider dispute/merge for wrong ones. · *Effort:* Medium · *Surface:* Off-Site Accounts
  - *Verify:* Manually open each profile and compare NAP
- **[Medium] 13 gallery links named only 'Button' with empty href**: Homepage 'See our work' caption-button anchors have href="" and no usable text; agents and screen readers see 13 identical nameless links.
  - *Fix:* Remove the caption buttons or give each a descriptive label and real destination in the Duda gallery widget. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* grep caption-button pages/home.html
- **[Medium] Booking depends on third-party Housecall Pro widget**: 'Book Online' relies on BookingWidget.js/api.housecallpro.com (blocked in render); an agent without JS or that blocks the host has no confirmed booking path other than phone/email.
  - *Fix:* Add a plain link to the Housecall Pro online booking URL (TO CONFIRM) plus visible phone and hours next to the button. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Open home page with api.housecallpro.com blocked and confirm a usable booking link exists
- **[Low] llms.txt generic and lacks business facts**: Auto-generated llms.txt lists 5 pages with generic descriptions; no address, phone, hours, service areas or services. No Google ranking weight; low expected impact.
  - *Fix:* Replace with fixes/03-robots-or-llms.txt draft after TO CONFIRM items are resolved (Duda may regenerate; check if editable). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* curl /llms.txt
- **[Low] Missing header/footer landmarks and duplicate H1s**: No <header>/<footer> or banner/contentinfo roles on home; /carpet-cleaning and /floor-and-vent-cleaning have 2 H1s.
  - *Fix:* Use one H1 per page; add banner/contentinfo landmarks if the Duda theme allows. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Inspect accessibility tree
- **[Low] Icon links have generic labels; tel formats inconsistent**: aria-labels are 'phone','email'; tel: appears as 8016749509 and 801-674-9509.
  - *Fix:* Use 'Call Extra Touch Cleaning (801) 674-9509' style labels and one tel:+18016749509 format. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* grep 'href="tel:' pages/home.raw.html
- **[Info] AI training permitted by default**: Content-Signal ai-train=yes with no per-bot rules; likely Duda default. Content-Signal is a draft proposal.
  - *Fix:* Confirm owner intent; set ai-train=no if training use is not wanted. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* curl robots.txt
- **[Info] No Markdown delivery, ai-catalog.json or WebMCP**: All 404 or absent; llms.txt is generic and lacks phone, service areas, hours. These are opportunities and drafts, with no ranking or citation promise.
  - *Fix:* Optional: hand-edit llms.txt (if Duda allows) with services, service areas, phone, hours (TO CONFIRM). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* curl -I /ai-catalog.json
- **[Info] Lighthouse Agentic Browsing and Agent-UX not measured**: Sandbox DNS blocks the scripts; PSI not attempted via script.
  - *Fix:* Run lighthouse_agentic.py and agent_ux_check.py from a networked machine. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* run scripts live

### Images (72/100)

**What works:** Every <img> in the corpus has an alt attribute (home 26/26, other pages 3/3). No missing alts.; Duda CDN delivers responsive variants: in a live mobile render the 1920w originals were replaced with 600w-1600w (e.g. Deep+Carpet+Cleaning-640w.png 28KB, 1600w 116KB) and content negotiation returned image/jxl; total image transfer after a full scroll was 5.4MB on mobile (62 image responses) and 3.6MB on desktop (64 responses). Large originals (4-6MB PNG) are not what a modern browser downloads.; Below-fold gallery and service images use lazy loading (loading=lazy plus JS data-src), so only 4 images load above the fold. The hero image is preloaded with fetchpriority=high (Link header) and was 427KB (jxl) at 1920w.; Gallery JPEGs are modest: 55-362KB at 1920w; 640w variants 36-131KB.; Header logo uses a 264w variant (18-37KB) with explicit width=568/height=382.

- **[Medium] 13 gallery/CTA links have the anchor text 'Button' and all point to the homepage**: crawl-summary.json homepage links: 13 links with text 'Button' and href https://www.extratouchcleaningspecialist.com/ . They provide no information to users of screen readers or to crawlers (generic anchor text) and are duplicate links to /. These are the Duda flex buttons around the 'See our work' gallery/section.
  - *Fix:* In the Duda editor give each button real text/aria-label (e.g. 'Book carpet cleaning in Sandy') and point to the proper target (/carpet-cleaning, booking link) or delete the empty button widgets. If gallery tiles are meant to open a lightbox, ensure they are keyboard accessible with an accessible name. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Crawl: zero links with anchor text 'Button'; screen-reader name for each is meaningful.
- **[Medium] Alt text is machine-generated, generic and partly repetitive; no service or location context**: Gallery alts read like auto-captions: 'A person is cleaning a rug with a machine.', 'A vacuum cleaner is cleaning a dirty carpet in a room.' (used twice, for two different photos), 'A staircase leading up to a pipe in a dark room.', 'A blue dryer is sitting on a carpet in a room.' (the file is Flood+Restoration, so the real subject is likely an air mover used in water damage restoration: TO CONFIRM). Before/after photos are described as 'A before and after picture of a dirty carpet' without saying what was cleaned. Logo alt 'A blue logo for extra touch cleaning specialist' is correct but wordy. Each alt is duplicated in aria-label (harmless, redundant). Two-thirds of the images are stock (pexels-photo-*) and the rest are Facebook photo downloads (numbered _n.jpg/_o.jpg filenames, probably real job photos: TO CONFIRM).
  - *Fix:* Rewrite alts to be specific and honest, e.g. 'Hot water extraction deep cleaning a living room carpet, Sandy UT' for real job photos; unique per image; mark decorative stock/background images alt="". Do not keyword stuff. Rename uploads (e.g. carpet-stain-removal-sandy-ut.jpg) when re-uploading. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* No two images share identical alt; each real job photo alt names service and context.
- **[Medium] Gallery images have no src in the server HTML and no width/height (JS-lazy data-src)**: home.raw.html: the 22 gallery/service <img> tags carry data-src only (src empty), loading=lazy, no width/height and no srcset (0 of 26 imgs have srcset; Duda swaps variants through JS). Rendered DOM shows them as 0x0 until scrolled. Consequences: (a) crawlers/AI fetchers that do not run JS see no image URLs for the gallery; (b) no intrinsic size attributes, so layout shift risk when each loads (CLS not measured here, no lab data); (c) native responsive srcset and sizes are not used.
  - *Fix:* Duda limits control here; confirm CLS in PageSpeed/CrUX before acting. Where the editor allows, use fixed-height gallery tiles/aspect ratio containers; consider fewer images (see next finding) and mark the first visible one eager. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* PageSpeed Insights CLS under 0.1 on mobile; gallery images appear in rendered HTML.
- **[Medium] Original PNG uploads are very large (3.7-6.5MB); the hero preload points at the 1920w variant**: curl -I on irp.cdn-website.com (no Accept negotiation): service photos Stain+Removal-1920w.png 5,649,831 B; Carpet+Protection 5,382,995 B; Deep+Carpet+Cleaning 4,430,665 B; Odor+Elimination 4,316,912 B; Flood+Restoration 3,655,377 B (about 23.4MB combined); preloaded hero 'Extra Touch Cleaning Specialist (1)-1920w.png' 6,450,011 B and a second '(3)' 6,155,531 B; 'Extra Touch Cleaning Specialist-1920w.png' 5,055,252 B. In a Chromium render the CDN served JPEG XL (hero 426,803 B, '(3)' 540,965 B), so real-world impact depends on browser support; browsers without jxl or AVIF/WebP negotiation may fall back to the PNG bytes. Mobile ATF cost in the render: 4 images, ~1.17MB (427K + 541K + 18K + 180K).
  - *Fix:* Re-upload photos as optimized JPEG/WebP at max ~1920px wide (target <250KB hero, <150KB others); avoid PNG for photos. Verify the hero on Safari/Firefox via DevTools network panel. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Network panel on Safari/Firefox mobile emulation: hero image transfer <300KB.
- **[Low] Logo served from a third-party S3 bucket as a 750x750 PNG and reused three times, first instance lazy-loaded**: housecall-attachments-production.s3.us-west-1.amazonaws.com/.../image_1587088350.png (750x750, 180,442 B transferred) is the schema logo and the header/footer/mobile logo. Displayed at 136-321 CSS px. On the homepage the first instance carries loading=lazy and zero size attributes, with fractional width="196.953125" on the footer copy. Logo is also a separate Duda copy (264w, 18KB). On inner pages sizes are absent on the header logo.
  - *Fix:* Use the Duda-hosted logo (already optimized) everywhere including JSON-LD, so it does not depend on a third-party bucket; set explicit integer width/height; do not lazy-load the above-the-fold logo. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Header logo loads from irp.cdn-website.com at <=40KB, not lazy.
- **[Low] Inner pages carry only 3 images (all logo); service imagery is CSS background so it has no alt text**: /carpet-cleaning, /floor-and-vent-cleaning, /reviews, /about-us contain just the logo twice plus a logo variant; the visible photo (e.g. the floor polisher on /carpet-cleaning) is a CSS background, giving no image-search signal. No real before/after or team/vehicle photos on service pages.
  - *Fix:* Add real job photos as <img> with descriptive alt on service pages; keep decorative hero backgrounds as CSS. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Each service page has >=2 content images with specific alt.
- **[Info] Gallery lacks captions and context**: The 'See our work' gallery uses caption-title items on some tiles (e.g. 'Tile & Grout Cleaning' via aria-labelledby on one image) but most tiles have no visible caption. Before/after photos are the strongest trust assets on the site and are not labelled with service or location.
  - *Fix:* Add short captions (service, neighborhood) to before/after photos; TO CONFIRM customer permission/job details. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Before/after tiles have captions.

### Supplementary

### Local SEO

**What works:** Name, address and phone are consistent across visible text and JSON-LD on every page; JSON-LD includes address, geo to 5 decimals, telephone, email and openingHoursSpecification; Links to Google Maps place, Yelp and Facebook; geo matches the Maps place coordinates; Click-to-call phone and booking CTA on every page; hours Mon-Fri 10:00-16:00 in schema; Homepage H2 mentions Sandy, UT; 12 service areas listed; About page says family-owned and nearly a decade serving Sandy

- **[High] Homepage-only schema; no areaServed, sameAs, or service nodes**: JSON-LD exists only on the homepage (WebSite + HomeAndConstructionBusiness). It has no areaServed, sameAs (Google, Yelp, Facebook), priceRange, image or aggregateRating. Inner pages have none. Telephone is '8016749509' with no +1 or formatting. Geo is 5 decimals (40.55124,-111.87864), which is good.
  - *Fix:* Add areaServed (the 12 areas), sameAs for the three profiles, telephone '+1-801-674-9509', image, and Service nodes on service pages. Consider a LocalBusiness subtype that fits cleaning (HomeAndConstructionBusiness is acceptable but generic). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Rich Results Test / Schema validator on home and /carpet-cleaning
- **[High] Service areas exist only as homepage text; no location or dedicated service pages**: The 12 areas (Sandy, Draper, Midvale, Cottonwood Heights, White City, Union, Alta, Willow Creek, Granite, Bell Canyon, Little Cottonwood, Eastridge) are listed only on the homepage. Only 5 indexable pages exist. Dedicated service pages are the top local organic factor (Whitespark 2026). Services such as air duct, dryer vent, tile and grout, stain removal, and water damage are subsections of 2 pages.
  - *Fix:* Build one page per core service (carpet, air duct and dryer vent, tile and grout, water damage) and unique city pages for the top 4-6 areas (Sandy, Draper, Midvale, Cottonwood Heights). Include local detail, FAQs and real job photos; avoid swapping only the city name (doorway risk). Drop or merge sub-areas that are not real cities, such as Alta, Granite and Eastridge, unless they are actually served (TO CONFIRM). · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* Count indexable service and location URLs in the sitemap
- **[High] No IICRC, insurance, guarantee or licence trust signals**: Searching the rendered pages found no mention of IICRC, insured, licensed or guarantee. The footer shows an empty 'License #' label. The only trust terms are 'family-owned' and 'nearly a decade' (about-us). For carpet, vent and water-damage work these are key conversion and E-E-A-T signals.
  - *Fix:* Add IICRC certification only if held (TO CONFIRM), plus insurance/bonding, any guarantee, and the licence number (or remove the empty 'License #' label). Add before/after photos with captions and technician bios. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Confirm credentials with the owner; check the IICRC Certified Firm locator (TO CONFIRM)
- **[Medium] TO VERIFY: No review content or aggregateRating on-site**: /reviews renders 175 words that are only nav, CTAs and footer; no review text or star rating visible in the rendered DOM. The review widget may be blocked in the sandbox (TO VERIFY in a real browser). Homepage JSON-LD has no aggregateRating/review. TO VERIFY: the /reviews page HTML contains two lazy-loaded Duda custom widgets (data-widget-id 7a6f5153... and b2f668c4..., config rows=4) and Housecall Pro/Yelp/Google references, but no review text. The widget script host was blocked in the audit sandbox, so reviews probably do display for real visitors. Check in a normal browser; if reviews show, the remaining issue is only that they are injected by JavaScript and are not crawlable text.
  - *Fix:* Embed real Google/Yelp reviews as crawlable text (named, dated excerpts, with service and city), add a review-request flow after each job, respond to every review. Add aggregateRating schema only if it matches visible reviews. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Open /reviews in Chrome/Safari on a normal network; confirm review cards render. Then View Source / Google's URL Inspection rendered HTML to see whether review text is in the indexed HTML.
- **[Medium] Street address shown on a service-area business**: The address 440 E 11000 S, Sandy, UT 84070 appears in schema and in the page markup on every page, and the site links a Google Maps place. The business serves customers at their homes (the area list indicates this). Whether the address is a home or shop is unknown (TO CONFIRM). Google's guidelines say service-area businesses without a customer-facing location should hide the address in the GBP.
  - *Fix:* If the address is a home or non-public premises, hide it in the GBP (set service areas) and remove it from visible text and schema streetAddress, keeping locality and region. If it is a real shop, keep it and say so (hours, directions). · *Effort:* Low · *Surface:* Off-Site Accounts
  - *Verify:* Check GBP: address hidden and service areas listed; compare with the site
- **[Medium] Broken internal link /house-cleaning (404) affects crawl and local relevance**: The homepage link labelled 'Floor & Vent Cleaning' points to /house-cleaning, which returns a Duda not-found page. The correct URL is /floor-and-vent-cleaning.
  - *Fix:* Repoint the link to /floor-and-vent-cleaning. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Crawl homepage links; expect no 404
- **[Medium] Weak local keywords in titles and headings**: The homepage title is 'Extra Touch Cleaning | Your Partner for a Clean Home', with no service or city. The /floor-and-vent-cleaning title has the typo 'Flloor'. Two H1s appear on the carpet and floor pages. The homepage H2 does mention 'Carpet Cleaning needs in Sandy, UT'.
  - *Fix:* Rewrite titles as 'Carpet and Air Duct Cleaning in Sandy, UT | Extra Touch', fix the typo, and use one unique H1 per page. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Re-crawl titles and H1s
- **[Medium] NAP consistent on site; off-site citations not verified**: Phone (801) 674-9509 and the address 440 E 11000 S, Sandy, UT 84070 match between visible text, schema and the page markup. The GBP place link has coordinates 40.5512554,-111.8786121, which match the schema geo (40.55124,-111.87864). Yelp and Google profiles could not be fetched (WebSearch unavailable; yelp.com not resolvable from this sandbox), so the NAP, rating and review count there are unverified. The email is a yahoo.com address.
  - *Fix:* Verify the NAP on GBP, Yelp (extra-touch-cleaning-specialist-sandy), Facebook, BBB, Angi, Thumbtack, Nextdoor, Apple Maps and Bing Places. Use a domain email. · *Effort:* Medium · *Surface:* Off-Site Accounts
  - *Verify:* Manually compare each profile's name, address and phone with the site
- **[Low] No embedded map or location-page signals on site**: The page markup has no Google Maps iframe embed, only a link to the maps place. A map would help only if the business has a public location. For a service-area business a service-area map or list suits better.
  - *Fix:* If a public shop, embed the map on the contact/about page; otherwise skip it and show the area list with real job photos. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Search the DOM for a maps iframe
- **[Info] GBP details not verifiable from this audit**: Primary category, secondary categories, services, photos, posts, Q&A, review count and rating, and review velocity could not be checked. No ratings or counts are quoted.
  - *Fix:* Audit the GBP manually: primary category such as 'Carpet cleaning service' (TO CONFIRM best fit), secondary categories (air duct cleaning, water damage restoration, upholstery cleaning), services and photos, weekly posts, review replies. · *Effort:* Medium · *Surface:* Off-Site Accounts
  - *Verify:* Open the GBP link and review the categories and reviews

_seo-maps not run (no DataForSEO); GBP rating, review count and directory citations unverified._

### Search Experience (SXO)

**What works:** Clear primary CTA: Book Online (Housecall Pro) plus tel: link repeated on every page and after every service block (home.html, carpet_cleaning.html); Service-per-section structure with anchor deep links (/carpet-cleaning#StainRemoval, /floor-and-vent-cleaning#AirDuctandDryerVentClean); Service area list (12 areas) on homepage; 24HR water damage service stated on /carpet-cleaning; Hours, phone and email visible in footer on every page

- **[High] Page-type mismatch: SERP rewards dedicated service/location pages and directories; site has 5 pages, 2 are mega-pages**: WebSearch for 'carpet cleaning Sandy UT', 'dryer vent cleaning Sandy UT', 'tile and grout cleaning Sandy UT' returned mostly directories/lead-gen (Angi, HomeAdvisor, Thumbtack, BBB) plus franchise per-service/per-city pages (Oxi Fresh has separate Sandy pages for carpet, tile and grout, commercial; Stanley Steemer Sandy location page; Dryer Vent Wizard geo page for Sandy). The target packs 7 carpet services into /carpet-cleaning and air duct/dryer vent, tile/grout, hardwood into /floor-and-vent-cleaning, each a few sentences under an anchor. No standalone page can match dryer vent, tile and grout, or water damage intent. Live Google local pack not observable via WebSearch (limitation); local pack is expected for these queries.
  - *Fix:* Create dedicated pages: dryer vent cleaning, air duct cleaning, tile and grout, water damage/flood restoration, pet stain/odor, hardwood. Give each its own title, H1, FAQ, process, schema and Book Online CTA. Keep hub pages. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* sitemap lists a URL per service; each ranks for its own '<service> Sandy UT' query
- **[High] No location pages; areas are a plain list**: Home lists Sandy, Draper, Midvale, Cottonwood Heights, White City, Union, Alta, Willow Creek, Granite, Bell Canyon, Little Cottonwood, Eastridge as unlinked text. Competitors (Oxi Fresh, Dryer Vent Wizard) use geo pages and name ZIPs (84070/84092/84093/84094). Mismatch for 'near me' and city+service queries.
  - *Fix:* Build city pages for Sandy, Draper, Midvale, Cottonwood Heights with real local content (neighborhoods, job photos, reviews from that area); link from homepage list; add areaServed to schema. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* each listed area name links to its own indexable page
- **[High] No price signals or process description**: No dollar amounts, 'free estimate', per-room/sq ft model, dry time or steps found on any page (grep for $ digits = 0 in all five pages). SERP aggregators lead with price ranges (HomeAdvisor Sandy avg about $228 carpet, Angi $307 duct/vent per snippets; third-party, unverified). Service copy is generic ('advanced techniques').
  - *Fix:* Add 'how it works' (quote, arrive, clean, dry time), what is included, starting prices or a pricing basis (TO CONFIRM actual prices), and an FAQ. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* each service page has pricing basis + 4-step process + FAQ
- **[Medium] TO VERIFY: Reviews page contains no reviews in the saved DOM**: pages/reviews.html text is only heading 'Read Our Customer Reviews' plus the nav/CTA/footer; 175 words and no review text, names or ratings. Likely a blocked third-party widget (hosts blocked in render, so TO VERIFY live). Homepage says 'Read our Reviews'. Footer shows an empty 'License #' label. SERP competitors show star averages and counts (e.g. Oxi Fresh 4.7 from 86 reviews on its page, per WebSearch snippet). TO VERIFY: the /reviews page HTML contains two lazy-loaded Duda custom widgets (data-widget-id 7a6f5153... and b2f668c4..., config rows=4) and Housecall Pro/Yelp/Google references, but no review text. The widget script host was blocked in the audit sandbox, so reviews probably do display for real visitors. Check in a normal browser; if reviews show, the remaining issue is only that they are injected by JavaScript and are not crawlable text.
  - *Fix:* Render reviews as static HTML (name, date, service, quote) with Review/AggregateRating only if real; surface 2-3 reviews on home and service pages; link Google/Yelp profiles; fill or remove empty 'License #' (TO CONFIRM licence number). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Open /reviews in Chrome/Safari on a normal network; confirm review cards render. Then View Source / Google's URL Inspection rendered HTML to see whether review text is in the indexed HTML.
- **[Medium] Dryer vent fire-safety and water-damage intents are under-served**: Dryer vent is one paragraph under a mixed H2 'Air Duct & Dryer Vent Cleaning' (mentions 'fire risks' only generally). 24HR water damage is two sentences with no response time, equipment, insurance or drying-verification detail. Both are high-urgency intents where trust and speed decide.
  - *Fix:* Dedicated dryer vent page (warning signs, frequency, before/after) and an emergency page with call-first CTA and tel: link above fold; confirm 24/7 claim vs. posted Mon-Fri 10-4 hours (TO CONFIRM). · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* emergency page ranks/answers 'flood carpet cleanup Sandy UT'; hours consistent
- **[Medium] Conflicting availability signals and broken nav link**: /carpet-cleaning says team is 'available around the clock' while footer/schema hours are Mon-Fri 10:00-4:00, Sat-Sun closed. Homepage links 'Floor & Vent Cleaning' to /house-cleaning (404) (pages/house_cleaning.html is the Duda not-found page); floor page also says 'professional house cleaning service', a service not offered.
  - *Fix:* Reconcile hours vs 24HR wording (add emergency line hours); fix the link to /floor-and-vent-cleaning; remove house cleaning wording. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* no /house-cleaning links; hours text consistent
- **[Medium] Trust signals weak: yahoo email, no license, no named owner or guarantee**: Contact is a yahoo.com address, License # blank, no insurance/guarantee/certifications text found; About page not scored for credentials here (see content/local findings). 'See our work' gallery has 13 'Button' links with no captions or before/after labels.
  - *Fix:* Add domain email, license/insured statement (TO CONFIRM), satisfaction guarantee wording (TO CONFIRM), captioned before/after gallery. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* footer shows real license; gallery items have captions

### Visual / Mobile

**What works:** Desktop (1366x900) above the fold shows logo, tap-to-call (801) 674-9509, yellow 'Book Online' button, nav, H1 'Discover the Extra Touch Difference', subhead 'Professional Carpet Cleaning for a Healthier, More Vibrant Home' and a second 'Book Online' CTA, all without scrolling (screenshots/homepage-desktop.png).; Mobile (390x844) shows a full-width blue bar with a large tap-to-call number (tel:8016749509) at the very top of every page tested, plus a hamburger menu (40x40 CSS px) and, on the homepage, the 'Book Online' hero button within the first viewport (screenshots/homepage-mobile.png).; No horizontal scroll: scrollWidth = 390 = viewport on /, /carpet-cleaning, /reviews. Base font 16px, H1 30px on mobile.; No cookie banner appeared on any tested page.; White text on darkened carpet hero is high contrast; the yellow CTA with black text is clearly legible.

- **[Medium] TO VERIFY: Reviews page shows a blank white area below the hero in this render**: screenshots/reviews-mobile.png: below the H1 'Read Our Customer Reviews' the first viewport is empty white. The reviews are most likely a third-party widget; render-blocked hosts (api.housecallpro.com, static-cdn.dwhitelabel.com, rtc.multiscreensite.com) are not reachable from this sandbox, so this may be a test limitation, not a site defect. Note that reviews page has only 175 rendered words. TO VERIFY: the /reviews page HTML contains two lazy-loaded Duda custom widgets (data-widget-id 7a6f5153... and b2f668c4..., config rows=4) and Housecall Pro/Yelp/Google references, but no review text. The widget script host was blocked in the audit sandbox, so reviews probably do display for real visitors. Check in a normal browser; if reviews show, the remaining issue is only that they are injected by JavaScript and are not crawlable text.
  - *Fix:* Verify in a real browser that the reviews widget renders. Also consider static, crawlable review text (with attribution to the source platform) so the page has indexable content if the widget fails. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Open /reviews in Chrome/Safari on a normal network; confirm review cards render. Then View Source / Google's URL Inspection rendered HTML to see whether review text is in the indexed HTML.
- **[Low] Mobile 'Book Online' and some secondary text links are under the 24px height measured on the element**: Measured interactive element boxes at 390px: Book Online link spans 22px high inside a visually ~44px yellow pill on the homepage hero (the pill itself meets 24px; inner link box is 22px). In the mobile menu/footer, links 'View all Reviews' (120x22), 'Chat with us' (280x22), 'call icon' (272x22) and the logo link (189x22) are 22px tall; footer 'housecallpro.com' link is 135x16 (13px on /carpet-cleaning). Counts below 24px height: 17 elements on /carpet-cleaning. WCAG 2.2 SC 2.5.8 (24x24 min) has spacing/inline exceptions, so most are likely compliant but the 16px/13px housecallpro link and stacked 22px links are at risk.
  - *Fix:* Add padding to footer/utility links so the tap area is at least 24px (ideally 44-48px) high; verify the hero Book Online hit area covers the whole yellow pill. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Re-run the touch-target measurement after the change; all links in footer and header >=24px.
- **[Low] Top bar phone number is the only tap-to-call above the fold on mobile; no sticky call/book bar**: The (801) 674-9509 bar at the top is a real tel: link (140x27 CSS px, large type), good. On inner pages (/carpet-cleaning, /reviews) there is NO Book Online button in the first mobile viewport (only the call bar and hamburger); the first viewport is logo plus hero H1. On /carpet-cleaning the 7 Book Online buttons appear only further down. The logo block (~136px logo plus 160px of header) consumes about 345px of the 844px viewport before hero content.
  - *Fix:* Add a Book Online button in the mobile header or a sticky bottom call/book bar on inner pages; reduce mobile header height. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* On a 390x844 viewport of /carpet-cleaning, 'Book Online' is visible without scrolling.
- **[Low] Above-the-fold copy does not state the service area or business type in the H1**: Hero H1 is 'Discover the Extra Touch Difference' (brand slogan, black text in DOM but white-rendered). Sandy, UT only appears in the band below the hero (desktop: at y~880, just under the fold; mobile: at y~1250/2=625 CSS px, inside the first viewport). The service-page hero uses 'Comprehensive Carpet Cleaning Services' without a location. The /carpet-cleaning page has a second H1 ('Experience the Extra Touch') at y=4663.
  - *Fix:* Put 'Carpet Cleaning in Sandy, UT' in the H1 or first hero line; make the second H1 an H2. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* H1 on / contains service and city; one H1 per page.
- **[Info] Mobile navigation is collapsed behind a hamburger; no visible service links**: Hamburger is 40x40 CSS px (meets 24px minimum, below the 44-48px guideline). Expanded menu items are 48-76px high, which is good.
  - *Fix:* Enlarge hamburger to >=44px. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Hamburger hit area >=44x44.

**Backlinks:** Not run: no Moz/Bing credentials and Common Crawl hosts blocked by sandbox network policy.

**Lab CWV medians (Playwright approximation, ms):**

| URL | Profile | LCP | FCP | TTFB | CLS | Long tasks |
|---|---|---|---|---|---|---|
| / | mobile | 6452 | 484 | 240 | 0.0193 | 4 |
| / | desktop | 464 | 232 | 119 | 0.0149 | 0 |
| /carpet-cleaning | mobile | 5332 | 1604 | 207 | 0.0489 | 3 |
| /carpet-cleaning | desktop | 720 | 376 | 95 | 0.0473 | 1 |
| /reviews | mobile | 3888 | 1532 | 215 | 0.0051 | 3 |
| /reviews | desktop | 640 | 380 | 97 | 0.0099 | 0 |

_LAB APPROXIMATION via Playwright through proxy; not field data; not Lighthouse; proxy/sandbox adds variable latency_

Screenshots: [`screenshots/`](screenshots/) (desktop and mobile above the fold). Raw specialist findings: [`findings/`](findings/).
