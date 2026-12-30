# SEO Audit: riggscustom.com

**Date:** 2026-12-29 · **URL:** https://riggscustom.com/ · **Business type:** Local home-remodeling contractor (service-area business), Chandler AZ and the East Valley

## 1. Executive Verdict

**SEO Health Score: 69/100**

Three rounds of fixes have turned the site around. Every page points to itself and has its own title, the business information is clean, the estimate form confirms each lead, and the photos are now served small: phones load the main image in about 3 seconds instead of 6 to 106 seconds, and each page downloads under 1 MB instead of about 28 MB. The one serious item left is privacy: 17 of the photos still carry the GPS location where they were taken, because the image service keeps that data and the original files are still online. Also still open: made-up addresses and the thank-you page can appear in Google, the 8 city pages are one template with the city name swapped, and the homepage badges need backing up.

**Fixed since the previous audit**

- ✅ All 23 pages now point to themselves as the main version (canonical fixed on 16 pages, including all 8 city pages)
- ✅ The relabelled testimonials are gone from all 8 city pages
- ✅ The header email link now opens info@riggscustom.com, matching what it shows, on every page
- ✅ Self-serving 5-star Review markup removed from the home and 6 service pages
- ✅ Business schema now links Facebook, Instagram and BBB (sameAs)
- ✅ Mobile menu and floating call buttons now have clear labels
- ✅ Gallery image descriptions are now short service labels instead of keyword-stuffed text
- ✅ Every page now has its own title and description (/services, /locations, /privacy-policy and /terms-and-conditions fixed)
- ✅ robots.txt now points to the sitemap
- ✅ The estimate form now checks that the lead was received before showing 'thank you', and sends the SMS consent choice
- ✅ FAQ answers are now part of the page text on the home and 6 service pages
- ✅ The two business entries in the schema are merged into one
- ✅ Service and city pages no longer scroll sideways on phones
- ✅ Photos are now served as small WebP images with lazy loading and set sizes: mobile pages load their main image in about 2.3-3.1 s instead of 6-106 s
- ✅ llms.txt is published with the business facts, services and service areas
- ✅ Gallery photos now have specific descriptions, and the favicon is small
- ✅ 'Page not found' and thank-you pages now get noindex and the right title from a script that runs before the page loads, which Google processes

**Top blockers**

1. Privacy: the 17 photos were re-uploaded, but the new copies still carry GPS location data, and the 17 old files are still public (images, content)
2. The 8 city pages are still 100% identical apart from the city name (content, technical)
3. Trust badges '15+ Years', '5.0 Rating' and 'Hundreds of Projects' are still unsupported on the page (content, local)
4. Mobile main-image load is 2.3-3.1 s in the lab: good on the homepage, just over the 2.5 s target elsewhere (performance)
5. Minor: unknown URLs still return status 200 (not 404), and the raw HTML says index, follow until the script runs (technical)

**Quick wins (this week)**

- Strip GPS location data (EXIF) from all project photos and re-upload; delete the originals from the media library
- Return a real 404 for unknown URLs (e.g. /locations/zzz currently builds a 'Zzz AZ' page) and noindex /thank-you
- Verify Google Search Console and Bing Webmaster Tools, submit the sitemap and request indexing for the city pages

## 2. Coverage & Data Limitations

| Item | Value |
|---|---|
| Pages crawled / HTML pages | 23 / 23 (crawl complete) |
| Sitemap URLs | 23 |
| Data sources used | Playwright render (system, via proxy), curl server-HTML and header checks, page_checks.py --file, content_quality.py, metadata_template.py, keyword_discover.py, Playwright lab CWV approximation, WebSearch, EXIF sample check (Pillow), Re-check 2026-12-29: curl server HTML of all 23 pages, Playwright render (390px), live bundle read, EXIF check of all 44 live images, Re-check 2 2026-12-29: curl server HTML (23 pages + 404 tests), Playwright render at 390px, live bundle index-vnuwNIAq.js, EXIF check of all 44 live images, Re-check 3 2026-12-29: curl server HTML (23 pages + 404 tests + llms.txt), throttled mobile lab (3 runs x 4 pages, raw/recheck-3/lab.json), EXIF check of 43 served WebP photos, Re-check 4 2026-12-29: curl server HTML (browser and Googlebot UA), Playwright render of 404 and thank-you pages, EXIF check of 43 served photos, Re-check 5 2026-12-30: curl server HTML (browser and Googlebot UA), EXIF check of all 50 served images and 5 new originals, HTTP check of the 17 old originals, Re-check 8 2026-12-30: curl server HTML (browser and Googlebot UA), inline head script read, EXIF check of 49 served images, HTTP check of old originals |
| Unavailable | GSC, GA4, CrUX, PageSpeed Insights (keyless quota), DataForSEO, Moz/Bing backlinks, Common Crawl, Lighthouse, transport_check.py (no local DNS), LeadConnector chat/review widgets (blocked hosts), BBB, Google Maps, Yelp, ROC registry (blocked hosts) |

- Audit ran in a cloud sandbox without local DNS: bundled claude-seo fetch/render/crawl/transport scripts could not run; the corpus was built with system Playwright and curl through the session HTTPS proxy.
- Pages were rendered with system Playwright, whose default launch runs Chromium without its sandbox on this container.
- The site serves an empty client-rendered shell to browser-style requests and prerendered HTML to curl and crawler user agents. Server-HTML findings use the prerendered version; what Google's real crawler receives should be confirmed in Search Console URL Inspection.
- LeadConnector chat, form and review widget hosts (widgets.leadconnectorhq.com, links.riggscustom.com) were blocked, so those widgets were not tested and the estimate form was not submitted.
- No Core Web Vitals field data (no CrUX/GSC). Performance figures are a Playwright lab approximation.
- No GSC/GA4 data: visibility is inferred from WebSearch; keyword volumes and difficulty are null by design.
- Off-site facts (Google Business Profile, BBB, ROC licence record, Yelp) could not be verified; several hosts were unreachable.
- Photo GPS check was a sample (12 images checked by the orchestrator, 31 by the content reviewer); coordinates were not read or stored.
- Backlink profile not assessed.
- Local SEO, SXO, Visual/Mobile, Agentic and Sitemap results are supplementary and not part of the weighted health score.
- Re-check 3 speed figures are lab measurements through this sandbox's proxy with the chat and review widgets blocked; they are not field data.

## 3. Weighted Score Breakdown

| Category | Weight | Score | Weighted | Top takeaway |
|---|---|---|---|---|
| Technical SEO | 22% | 75 | 16.5 | Location pages are near-identical (doorway risk) |
| Content Quality | 23% | 55 | 12.7 | Location pages are one template with the city name swapped |
| On-Page SEO | 20% | 75 | 15.0 | Thin hub pages |
| Schema / Structured Data | 10% | 76 | 7.6 | 8 of 23 pages have no structured data |
| Performance (CWV) | 10% | 72 | 7.2 | Browsers receive an empty client-rendered shell; prerendered HTML goes to other clients |
| AI Search Readiness | 10% | 69 | 6.9 | Brand is not surfaced for brand or local queries in the proxy check |
| Images | 5% | 70 | 3.5 | Resized WebP copies still carry the photos' GPS location |
| **Total** | 100% |  | **69** |  |

Supplementary (not weighted): Local SEO **42**, SXO **51**, Visual/Mobile **not scored**, Sitemap **68**, Agentic **not measured (5/10 offline checks)**.

## 4. Keyword Opportunities & Questions

_Data source: WebSearch. Unmeasured. 10 WebSearch queries, no autocomplete. Priority is a judgement from intent, service fit and observed SERP makeup; the search tool is US-only, not geolocated, and does not report rank order reliably or show map packs. Volume, difficulty, CPC and position are null. SERPs observed: directories (Angi, HomeAdvisor, Houzz, BBB, Thumbtack, HomeGuide) plus contractor city/service pages, led by phxhomeremodeling.com. Volumes, difficulty and positions are unmeasured (null)._

| Keyword | Intent | Opportunity | Action | Target URL |
|---|---|---|---|---|
| home remodeling contractor Chandler AZ | transactional | High | Targeted by home title and H1; /services, /locations and legal pages reuse the same title | / |
| home remodeling Chandler AZ | commercial | High | Templated page; canonical points to homepage; overlaps the homepage, so give it distinct local proof | /locations/chandler |
| kitchen remodel Chandler AZ | transactional | High | Dedicated page, self-canonical; no prices or project case studies | /services/kitchen-remodeling |
| bathroom remodel Chandler AZ | transactional | High | Dedicated page, self-canonical; no prices or project case studies | /services/bathroom-remodeling |
| bathroom remodel Gilbert AZ | transactional | High | Partial: generic city page, canonical points to homepage | /locations/gilbert |
| tub to walk-in shower conversion Gilbert / East Valley | transactional | High | Section only on bathroom page | new: /services/walk-in-showers |
| kitchen remodel cost Chandler AZ | informational | High | Missing | new: /guides/kitchen-remodel-cost-chandler |
| bathroom remodel cost Gilbert / East Valley | informational | High | Missing | new: /guides/bathroom-remodel-cost-east-valley |
| do I need a permit to remodel a kitchen or bathroom in Chandler | informational | Medium | Thin: one FAQ on the Chandler location page | new: /guides/chandler-remodel-permits |
| whole home remodel Chandler AZ | transactional | High | Dedicated page; no cost or phasing detail | /services/full-home-renovation |
| whole home remodel cost and timeline East Valley | informational | Medium | Partial: timeline FAQ; no cost content | /services/full-home-renovation |
| general contractor Chandler AZ | commercial | Medium | Partial: phrase not a page target | /services/full-home-renovation |
| design-build remodeler Gilbert Mesa AZ | commercial | Medium | Partial: 'design-build' used on kitchen page; no process page | /about |
| home remodeling Gilbert AZ | transactional | High | Templated; canonical points to homepage | /locations/gilbert |
| home remodeling Mesa AZ | transactional | Medium | Templated; canonical points to homepage | /locations/mesa |
| cabinet painting Chandler AZ | transactional | Medium | Section and timeline FAQ only | /services/interior-painting |
| LVP flooring installation Chandler AZ | transactional | Medium | Covered as a section and FAQ | /services/flooring |
| commercial tenant improvement contractor Chandler AZ | transactional | Low | Dedicated page; no commercial projects shown in gallery or testimonials | /services/commercial-renovation |
| licensed remodeling contractor East Valley ROC | commercial | Low | ROC #359112 shown site-wide; no ROC lookup link observed in text reviewed (TO CONFIRM) | /about |
| Riggs Custom Renovations reviews | navigational (tracking only) | High | Page has 4 quotes; canonical points to homepage; site and profiles did not surface in the one brand search | /testimonials |

_Questions: question-mining fallback (WebSearch result themes and on-site FAQs; live Google PAA boxes not visible)_

| Question | Source | Target |
|---|---|---|
| How much does a kitchen remodel cost in Chandler? | search: cost pages in results | new: /guides/kitchen-remodel-cost-chandler |
| How much does a guest or primary bathroom remodel cost in Gilbert? | search: competitor cost figures in results | new: /guides/bathroom-remodel-cost-east-valley |
| How much does a whole-home remodel cost? | search: competitor cost figures in results | /services/full-home-renovation |
| Do I need a permit to remodel a kitchen or bathroom in Chandler? | search: City of Chandler permit manual and third-party permit page | new: /guides/chandler-remodel-permits |
| Does my HOA need to approve an interior remodel? | search: competitor claim in Gilbert results | new: /guides/chandler-remodel-permits |
| How long does a remodel take? | site: home FAQ | / |
| How long does a full kitchen remodel take? | site: kitchen FAQ | /services/kitchen-remodeling |
| Can you convert my bathtub into a walk-in shower? | site: bathroom FAQ | new: /services/walk-in-showers |
| How long does a tub-to-shower conversion take? | search: review and HomeAdvisor themes | new: /services/walk-in-showers |
| Do I need to move out during a full home renovation? | site: full-home FAQ | /services/full-home-renovation |
| Should I paint or replace my kitchen cabinets? | inferred: from cabinet painting section | /services/interior-painting |
| What warranty do you offer and what does it cover? | site: home FAQ | / |
| How do I verify an Arizona contractor's ROC license? | search: advice repeated in result summaries | /about |

## 5. Competitor Snapshot & Content Gaps

_Selection: Real remodelers recurring in this audit's WebSearch results for East Valley queries: Phoenix Home Remodeling (most frequent, across Chandler, Gilbert and Mesa queries) and Premier Design-Build-Remodel (Mesa, design-build query). Not a ranking measurement. Competitor facts come from search-result summaries and listings, are self-reported and unverified; competitor pages were not fetched (host blocked)._

Competitors: Phoenix Home Remodeling, Premier Design-Build-Remodel

| Dimension | This site | Phoenix Home Remodeling | Premier Design-Build-Remodel |
|---|---|---|---|
| Local landing pages | 8 templated city pages (about 55% shared sentences), canonicalized to home | City x service pages for Chandler, Gilbert, Mesa surfaced (self-published) | Not observed (only listings seen) |
| Cost / pricing clarity | No dollar figures found in server HTML | Self-reported ranges (whole home $150K-$300K) and $20,000 minimum | Not observed |
| Project proof | Gallery of category-labeled images; 4 first-name testimonials | Named homeowner project pages in Chandler and Gilbert (self-published) | Not observed |
| Reviews | '5.0 Rating' claim on home with no source link seen in page text (TO CONFIRM) | Self-reported 4.9 across 200+ | Listing reports BBB A+; review count not observed |
| Warranty | 2-Year Labor Warranty (self-reported) | 2-year labor warranty (self-reported) | 10-year labor warranty (self-reported via listings) |
| Third-party presence | Own site and profiles did not surface in the brand search | Houzz, Alignable, Builder, Patch listings surfaced | Houzz, MapQuest, Lantern, HomeAdvisor listings surfaced |

| Gap | Competitors covering it | Site today | Recommendation |
|---|---|---|---|
| City pages indexable and unique | Phoenix Home Remodeling publishes city/service pages (self-published) | 8 pages exist; canonical to home; templated | Fix canonicals first, then add per-city projects, permit office facts and reviews. Do not add more city pages until then. |
| Remodel cost guides (kitchen, bath, whole home) | Phoenix Home Remodeling; HomeAdvisor, HomeBlue, Block Renovation | None | Publish ranges from Riggs' own job data (TO CONFIRM); do not copy third-party figures. |
| Project case studies | Phoenix Home Remodeling named project pages | Gallery images with category labels only | One page per real job: city, scope, duration, photos, client permission; link from service and city pages. |
| Walk-in shower / tub-to-shower | Gilbert results include bath firms and reviews on conversions | Section and FAQ on bathroom page | Dedicated page with options, pan type, timeline, accessibility. |
| Permits and HOA | City manual, permitmint.com | One short FAQ per city page | Guide citing City of Chandler sources; verify every rule with the city. |
| Off-site listings and reviews | Both competitors appear on Houzz and other listings | Brand search showed only unrelated Riggs-named firms; Google/BBB/social links exist on site | Verify Google Business Profile, claim Houzz/Angi/HomeAdvisor, request reviews. |
| Warranty, process and licensing page | Premier 10-year and Phoenix Home Remodeling 2-year (self-reported) | 2-Year claim without terms | Publish written terms, process steps, ROC verification link. |
| Cabinet painting vs replacement | Not assessed | Section only | Comparison article linking painting and kitchen pages. |

## 6. AI Search & Agentic Readiness

All search and AI crawlers are allowed (robots.txt Allow / for all). There is no llms.txt (404) and no AI-specific policy. The 16 wrong canonicals hide the city pages from AI search too; sameAs lists only BBB; and the brand did not surface in 6 search-proxy queries.

AI readiness score **50** · agentic Not measured (Lighthouse unavailable); 5/10 offline agent-readiness checks pass · llms.txt: Present (published 2026-12-29)


### Search & Entity Grounding Check (WebSearch Proxy)
Tested 2026-12-29, recheck 2027-01-28. _Point-in-time proxy check using the WebSearch tool (US-only), not a live ChatGPT, Perplexity, Gemini or AI Overviews measurement. Results vary by model, session and location; directional only. Sources are as returned by the tool._

| Query | Brand mentioned | Site cited | Sources seen |
|---|---|---|---|
| Riggs Custom Renovations | No | No | homeadvisor.com/rated.RiggsConstruction.37749676.html, homeadvisor.com/rated.RiggsRenovating.161359866.html, guildquality.com/RiggsMartin, angi.com/.../riggs-remodeling-reviews-308522.htm, buildzoom.com/contractor/riggs-restoration-remodeling |
| Riggs Custom Renovations Chandler AZ | No | No | buildzoom.com/contractor/riggs-restoration-remodeling, homeguide.com/az/chandler/home-remodeling, phxhomeremodeling.com/general-contractor-chandler-az/, homeadvisor.com/rated.RiggsConstruction.37749676.html, bbb.org/us/az/chandler/category/home-renovation |
| kitchen remodeling Chandler AZ | No | No | phxhomeremodeling.com/kitchen-remodel-in-chandler/, bbb.org/us/az/chandler/category/kitchen-remodel, match.angi.com, homeadvisor.com, homeguide.com/az/chandler/kitchen-remodeling |
| bathroom remodel Gilbert AZ | No | No | thumbtack.com/az/gilbert/bathroom-remodeling, thisoldhouse.com/near-me/arizona/gilbert/bathroom-remodeling, phxhomeremodeling.com, homeguide.com/az/gilbert/bathroom-remodeling, homeadvisor.com |
| home remodeling contractor Chandler | No | No | angi.com/companylist/us/az/chandler, thumbtack.com/az/chandler/remodeling-contractors, houzz.com, phxhomeremodeling.com, homeguide.com/az/chandler/home-remodeling |
| how much does a bathroom remodel cost in Chandler AZ | No | No | thisoldhouse.com/near-me/arizona/chandler/bathroom-remodeling, blockrenovation.com, phxhomeremodeling.com/bathroom-remodel-chandler/, homeguide.com/az/chandler/bathroom-remodeling/, contractorplus.app |

### Off-Site Entity Consistency
Canonical name: **Riggs Custom Renovations LLC** · variants: Riggs Custom Renovations, Riggs Custom Renovation (directory variant), Riggs Custom (title tags)

| Platform | Name | Phone | Address | Notes |
|---|---|---|---|---|
| Website | Riggs Custom Renovations LLC (also 'Riggs Custom Renovations') | (480) 463-6651 | Chandler, AZ (no street) | ROC #359112; info@ text with Gmail mailto |
| Google Maps | not observed | not observed | not observed | Host not fetchable; profile contents unverified. Site shows '5.0 Rating' beside a Google icon. |
| BBB | riggs-custom-renovations-llc (from URL slug) | not observed | Tempe, AZ (from URL path only) | Not fetched; rating and accreditation not observed. City differs from site's Chandler. |
| Facebook | not observed | not observed | not observed | Not fetched; not returned by search. Not in sameAs. |
| Instagram | not observed | not observed | not observed | Not fetched; not returned by search. Not in sameAs. |
| BestOfArizona directory | Riggs Custom Renovation (singular) | (480) 463-6651 | 2450 S Gilbert Rd #100, Chandler, AZ 85286 | Search summary only. Reports 5.0 from 23 Google reviews and also says no reviews; unverified. A law firm is also listed at Suite 100 (MapQuest). Address TO CONFIRM. |
| BuildZoom | Riggs Custom Renovation LLC (singular) | not observed | Tempe, AZ | Search summary only; license matches ROC #359112 per summary. |
| DesigningIdea | Riggs Custom Renovation (singular) | not observed | not observed | Search summary only: CR-61, active, expires 2027-05-31, licensed since 2025. |
| Yelp / Houzz / Angi | not observed | not observed | not observed | No profile for this business surfaced in searches; absence is not proof none exists. |

**Fact contradictions:**
- Name: 'Riggs Custom Renovations' (site) vs 'Riggs Custom Renovation' (BuildZoom, BestOfArizona, DesigningIdea)
- Location: Chandler (site schema) vs Tempe (BBB URL, BuildZoom); street address 2450 S Gilbert Rd #100 appears on a directory but not on the site
- Email: visible info@riggscustom.com vs linked riggscustomrenovations@gmail.com
- Testimonials: same two quotes attributed to 8 different cities
- Experience: '15+ Years' marketing claim vs directory 'licensed since 2025' (different measures; wording TO CONFIRM)
- Note: '18+' in terms is the SMS age requirement, not an experience claim; it is not a contradiction

## 7. Top Copy-Paste Fixes

**1. Remove the location data from the photos.** This is the main item left. The image service now shrinks every photo, but it keeps the GPS location: 17 of the 43 photos visitors receive still contain it. The original files are also still public. For each photo:
1. Re-export it without location data (on iPhone, Share → Options → turn off Location).
2. Upload it and swap it into the page.
3. Delete the original from the media library.

**2. Optional: return a real 404.** Unknown addresses and /thank-you now get noindex from a script, which Google processes. If GoHighLevel can return HTTP status 404 for unknown addresses, and put the noindex tag straight into the page HTML, that's cleaner still.

**3. Back up or remove the homepage badges** "15+ Years Experience", "5.0 Rating" and "Hundreds of Projects".

**4. Give each city page real local content.** That means projects completed there, the neighbourhoods served, permit notes and a review from that city.

## 8. Category Findings

### Technical SEO (75/100)

**What works:** robots.txt now lists the sitemap; Mobile pages no longer scroll sideways (390-392px at a 390px screen); Every page now declares its own URL as canonical (23/23) and og:url matches; robots.txt allows all crawlers; no meta robots noindex on the 23 sitemap pages; http->https and www->apex are 301s; query strings are canonicalised by the existing tag; Prerendered HTML (one H1) for all 23 URLs with a Chrome user agent; a sample of them returned the same with Googlebot, Bingbot, GPTBot, ClaudeBot and PerplexityBot user agents; The 6 /services/* pages self-canonicalise; lang, viewport and doctype present; Asset-like missing URLs (/llms.txt, /sitemap_index.xml, /assets/nope.js, /favicon.ico) return a real 404 (the first three checked carry a custom page); Hashed JS asset is gzip-served with a one-year immutable cache; /sitemap.xml returns 200 text/xml, parses as valid XML, 23 unique URLs, 3,344 bytes (well under 50,000 URL / 50 MB limits); Exactly matches the 23 crawled pages; all 200, HTTPS, apex, no query strings

- **[High] Location pages are near-identical (doorway risk)**: Body sentences (5+ words, header/footer removed) on the 8 /locations/* pages are about 67% identical between pairs; after replacing the city name they are about 99.8% identical. Below the 60%-unique gate for location pages. Re-check 2: pages grew to 661-680 words but remain 100% identical once the city name is normalised.
  - *Fix:* Add genuine per-city content (real projects, photos, attributable reviews, permit or HOA notes that the business can verify), or consolidate cities with nothing distinct. Do not add more city pages until then. · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* Pairwise city-normalised sentence overlap under 40%
- **[Medium] Browser-style requests get an empty client-rendered shell; other requests get prerendered HTML**: Adding the header "Sec-Fetch-Dest: document" (sent by real browsers) returns a 2,937-byte shell (empty #root, homepage title and canonical, even for /services/flooring). Without it the same URL returns prerendered HTML (e.g. /about 20,585 bytes), for every user agent tested. So visitors render client-side from a 641 KB JS bundle (164 KB gzipped), and crawlers see a different initial document. Whether Google receives the shell was not verified.
  - *Fix:* Serve the same prerendered HTML to all requests (preferred), or confirm with Search Console URL Inspection that Googlebot gets the prerendered version. Ensure shell and prerender never disagree on title or canonical. · *Effort:* Medium · *Surface:* Hosting/DNS
  - *Verify:* curl -s -H 'Sec-Fetch-Dest: document' https://riggscustom.com/about contains the H1
- **[Medium] Trailing-slash, case and /index.html variants serve 200 duplicates without prerender**: /about/, /services/flooring/, /About, /ABOUT, //about, /Services/Flooring, /index.html, /services/flooring.html all return 200 with the 2,887-byte shell and a homepage canonical. Rendered /about/ and /About show the About page.
  - *Fix:* 301 to the lowercase, no-slash URL at Cloudflare; self-canonicals (above) cover the rest. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* curl -sI https://riggscustom.com/about/ returns 301 to /about
- **[Medium] No security headers**: curl -sI on / (and raw/home.headers) shows no Strict-Transport-Security, Content-Security-Policy, X-Frame-Options, X-Content-Type-Options, Referrer-Policy or Permissions-Policy.
  - *Fix:* Add HSTS (start with a short max-age), X-Content-Type-Options: nosniff, Referrer-Policy and frame-ancestors via Cloudflare Transform Rules; introduce CSP in report-only mode first because of the third-party widgets. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* curl -sI https://riggscustom.com/ lists strict-transport-security and x-content-type-options
- **[Low] Unknown URLs return 200 (soft 404); any /locations/<slug> builds a location page**: /zzz-not-exist-123, /services/zzz, /locations/zzz return HTTP 200 with a 2,887-byte shell titled as the homepage, canonical = homepage, no noindex. Rendered: /zzz-nope shows "404"; /locations/zzz renders a full page "HOME REMODELING IN ZZZ AZ" titled "Home Remodeling Zzz AZ | Riggs Custom Renovations". /llms.txt correctly returns 404, so the gap is extensionless paths. Re-check 2: unchanged (/locations/zzz and /made-up-page return 200 with index,follow; /thank-you still index,follow with the homepage title). Re-check 3: unchanged. Re-check 4 (2026-12-29): half fixed. In a browser the page now renders "Page not found" / "Thanks!" with <title> updated and meta robots "noindex, follow". But the prerendered HTML served to Googlebot and other crawlers is unchanged: homepage title, robots "index, follow", canonical to https://riggscustom.com/, HTTP 200. The prerender layer must output the same title and noindex (and ideally a 404 status). Re-check 5: prerendered HTML still unchanged. Re-check 8 (2026-12-30): mostly fixed. A new inline <head> script runs before the app boots and, for /thank-you and any path outside the 23 public routes, sets meta robots to "noindex, follow" and the correct title; the app then removes the canonical. Google renders JavaScript, so it should now see noindex. Remaining: the raw HTML still says "index, follow" with a canonical to / before the script runs, and the status is still 200 rather than 404.
  - *Fix:* Restrict the city route to the 8 real slugs; serve status 404 with noindex for unknown paths (Cloudflare/GoHighLevel routing rule; platform support TO CONFIRM). · *Effort:* Medium · *Surface:* Hosting/DNS
  - *Verify:* curl -sI https://riggscustom.com/locations/zzz returns 404
- **[Low] Small tap targets in footer links**: Headless 390 px run: footer text links (Services, Gallery, city names) render under 24 px tall.
  - *Fix:* Add vertical padding so targets are at least 24 px (48 px preferred). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Footer link boxes are >=24 px tall
- **[Low] /thank-you is indexable with homepage metadata**: Route exists in the JS bundle; curl /thank-you returns 200 shell, homepage title and canonical, no robots noindex (rendered H1 "Thanks!"). Re-check 2: unchanged (/locations/zzz and /made-up-page return 200 with index,follow; /thank-you still index,follow with the homepage title). Re-check 3: unchanged. Re-check 4 (2026-12-29): half fixed. In a browser the page now renders "Page not found" / "Thanks!" with <title> updated and meta robots "noindex, follow". But the prerendered HTML served to Googlebot and other crawlers is unchanged: homepage title, robots "index, follow", canonical to https://riggscustom.com/, HTTP 200. The prerender layer must output the same title and noindex (and ideally a 404 status). Re-check 5: prerendered HTML still unchanged. Re-check 8 (2026-12-30): mostly fixed. A new inline <head> script runs before the app boots and, for /thank-you and any path outside the 23 public routes, sets meta robots to "noindex, follow" and the correct title; the app then removes the canonical. Google renders JavaScript, so it should now see noindex. Remaining: the raw HTML still says "index, follow" with a canonical to / before the script runs, and the status is still 200 rather than 404.
  - *Fix:* Set noindex and its own title. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Rendered /thank-you has meta robots noindex
- **[Low] http://www takes two redirects**: http://www.riggscustom.com/ -> 301 https://www.riggscustom.com/ -> 301 https://riggscustom.com/.
  - *Fix:* Redirect directly to the https apex. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* curl -sI http://www.riggscustom.com/ Location is https://riggscustom.com/
- **[Low] No lastmod**: No <url> has <lastmod>.
  - *Fix:* Emit accurate lastmod from real content changes only. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* sitemap.xml contains accurate lastmod values
- **[Info] IndexNow not evidenced**: No IndexNow key or submission was observed; a key file at an unknown name cannot be ruled out.
  - *Fix:* Optionally submit URLs via IndexNow after the canonical fix. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* Bing Webmaster Tools shows IndexNow submissions
- **[Info] No AI-crawler rules (llms.txt now published)**: /llms.txt is 404; robots.txt has no AI-specific tokens, so AI crawlers are allowed by the * group.
  - *Fix:* No action needed for crawl access; llms.txt is optional. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* n/a
- **[Info] changefreq and priority are ignored by Google**: All entries set both.
  - *Fix:* Optional removal. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* n/a

### Content Quality (55/100)

**What works:** Phone, ROC #359112 and hours consistent across pages; Named owner with a real first-person story and family photo; Gallery contains real phone photography (camera EXIF), including in-progress work; Service pages are well structured, specific on scope (e.g. Schluter-Kerdi in bathroom FAQ) and stay on topic; content_quality.py: overall 76-93 across pages; low filler and repetition; Server-rendered text; privacy and terms pages present, dated June 2026

- **[High] Location pages are one template with the city name swapped**: With city names normalised, 100% of body sentences match across all 8 location pages (0 unique sentences of 49 per page; 71% match even without normalising). Includes claims such as 'historic neighborhood' for every city. Pattern matches scaled/doorway content. Re-check 2: pages grew to 661-680 words but remain 100% identical once the city name is normalised.
  - *Fix:* Rebuild per the uniqueness plan in fixes/05; noindex or consolidate cities with no real project evidence. · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* Each indexed city page has local project photos, a sourced review and at least 40% unique sentences.
- **[High] Project photos on the live site carry GPS EXIF data**: 15 of 31 sampled home/gallery images served from vibe.filesafe.space contain EXIF GPS latitude (camera data: iPhone models, 2024-2026). This can disclose clients' home locations. Coordinates were not extracted into this report. Re-check 2026-12-29: still present, 16 of 44 live images carry GPS EXIF (coordinates not read). Re-check 2 (2026-12-29): still 16 of 44 live images. Re-check 3: the photos are now served as resized WebP through images.leadconnectorhq.com, but 17 of 43 served copies still carry GPS EXIF (the service keeps it), and the original files are unchanged and still public. Re-check 4: unchanged (17 of 43 served photos; same 49 files). Re-check 5 (2026-12-30): all 17 photos were re-uploaded under new files (12 on the GoHighLevel media library with descriptive names such as bathroom-after-homepage.jpg, 5 on vibe.filesafe.space), but every new copy still carries GPS EXIF, so the location was not removed before upload. The 17 old original files still return HTTP 200 and are publicly reachable. Coordinates were not read. Re-check 8: unchanged (17 served photos still carry GPS; old originals still public).
  - *Fix:* Strip EXIF (keep orientation applied to pixels), re-upload, replace URLs, delete the originals from the media library; check other pages' images too. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* exiftool -gps:all returns nothing for every live image.
- **[High] Gallery and before/after sliders give weak or misleading project evidence**: Gallery has 224 words, 19 tiles, no captions, city, scope or date; all alts read '<Category> Remodel'. Tiles 25 and 26 in sampling are byte-identical files; several others repeat the same shower/room. 'Living Space Before' and 'After' both show finished plank flooring; 'Bathroom Before' shows a newly tiled shower without glass; 'Full Home After' shows unpainted drywall. These read as progress shots rather than before/after.
  - *Fix:* Replace with true matched before/after pairs or relabel 'During / After'. Group photos into captioned project write-ups. Confirm every photo is Riggs' own work. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Every gallery project has city, scope, duration, and true before/after labels; no duplicates.
- **[High] Headline trust numbers are unsubstantiated or ambiguous**: Home claims '15+ Years Experience', 'Hundreds of Projects', '5.0 Rating' (no source or count); /testimonials says 'hundreds of satisfied homeowners' but shows 4. Home/About also say 8 years of project management and construction from age 15. These can all be true (personal experience since 15 vs company age) but the page does not say which. Note: the '18+' in Terms is the SMS user age requirement, not an experience claim.
  - *Fix:* TO CONFIRM each figure. State 'Tanner has worked in construction since age 15; company founded [YEAR]'. Link the rating to its source with review count or remove it. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Each number on the site has a written source.
- **[Medium] Reviews page is thin and unverifiable**: 290 words, 4 short quotes with initials only, no dates, source links or embedded Google/BBB reviews. Home 'What Homeowners Say' section rendered empty (possibly the blocked LeadConnector widget; not confirmed). Update 2026-12-29: the old quotes were removed; /testimonials now loads a GoHighLevel review widget (iframe from links.riggscustom.com, blocked in this sandbox). No review text is in the page HTML, so search engines see no reviews there.
  - *Fix:* Show sourced reviews as server-rendered text with links to Google and BBB profiles. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* /testimonials links each review to its source; home section shows text in raw HTML.
- **[Medium] Absolute guarantees conflict with the stated 2-year warranty**: Bathroom page: 'guarantees your shower will never leak or harbor hidden mold' (FAQ schema), 'completely leak-proof', 'built to last a lifetime', 'guaranteed waterproofing'. Home FAQ offers a 2-Year Labor Warranty. No warranty terms page exists.
  - *Fix:* Replace with the actual warranty terms and publish a warranty page (TO CONFIRM terms). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Search for 'never leak' and 'lifetime' returns nothing.
- **[Medium] Thin E-E-A-T on owner and company**: About page tells a good story (ASU degree, started at 15) but names no ROC licence class, team or trade subcontractors, certifications, insurer, or specific past projects. No author/reviewer attribution elsewhere. No street address (acceptable for a service-area business) and BBB listing is under Tempe while site says Chandler.
  - *Fix:* Add the trust block in fixes/05; reconcile city on BBB. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* About page lists licence class with ROC lookup link; BBB city matches.
- **[Medium] No cost, process or decision content**: 23 pages contain no price ranges, step-by-step process, permit guidance or project case studies. Service pages (749-862 words incl. chrome) are generic and could describe any contractor; 'premier'/'leading' claims are unsupported.
  - *Fix:* Add process, timeline, cost-driver sections and 1 case study per service; drop 'leading'/'premier'. · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* Each service page links to a case study and has a process section.

### On-Page SEO (75/100)

**What works:** Every page now has its own title and description (no duplicates); Every page has exactly one H1; home and service H1s carry service + Chandler, AZ; Six service pages have unique titles (52-57 chars) and descriptions (143-152 chars); Every sitemap page is linked from all 22 others (header/footer); service and city anchors are descriptive in navigation and footer; All images have alt text; OG and Twitter card tags present on every page

- **[Medium] Thin hub pages**: Visible body words per page_checks: /locations 114, /gallery 156, /services 174.
  - *Fix:* Add short useful copy: service summaries, project descriptions, area overview. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Each hub has meaningful unique copy
- **[Medium] Metadata claims not matched by page content**: /testimonials description names Phoenix, but the 4 reviews shown are Gilbert, Chandler, Scottsdale and Mesa. /gallery description names commercial renovations, but filters and image alts show only Kitchens, Bathrooms, Full Home and Flooring. Testimonials page also says "hundreds of satisfied homeowners" (TO CONFIRM).
  - *Fix:* Use the CSV descriptions; substantiate or remove the "hundreds" claim. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Descriptions list only what the page shows
- **[Low] Generic "Learn More" anchors on service cards**: 6 "Learn More" links on 17 pages (page_checks).
  - *Fix:* Use "Kitchen remodeling details" or similar, or make the card heading the link. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* No generic-anchor-text finding
- **[Low] Heading level skips**: heading-level-skip on 19 pages; a tel:4804636651 link with no accessible text on all 23 pages. Update 2026-12-29: the icon phone link now has an accessible name; heading skips remain.
  - *Fix:* Use sequential headings; add aria-label "Call (480) 463-6651". · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* page_checks clean
- **[Low] One title over 60 characters**: /locations/apache-junction title is 61 characters.
  - *Fix:* Use CSV title. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Length <=60

### Schema / Structured Data (76/100)

**What works:** One business entity (@id #business) used site-wide; all @id references resolve; JSON-LD format, https://schema.org context, absolute URLs; all blocks on 15 pages parse; Server-rendered, so crawlers see markup without JavaScript; Home has WebSite, WebPage and business nodes with phone, hours, 8 service cities; Service pages have Service (provider, areaServed) and BreadcrumbList

- **[Medium] 8 of 23 pages have no structured data**: /about, /contact, /gallery, /testimonials, /locations, /services, /privacy-policy, /terms-and-conditions have zero JSON-LD, Microdata or RDFa.
  - *Fix:* Deploy fixes/01 site-wide and fixes/03 on /about. Optionally ContactPage (/contact) and CollectionPage (/gallery, /locations, /services). No Review markup on /testimonials. None of these page types creates a rich result on its own. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Each indexable page returns at least the business node.
- **[Medium] Location pages lack page-level schema**: All 8 carry only the generic business pair: no WebPage, Service with the city as areaServed, or BreadcrumbList. Re-check 2: pages grew to 661-680 words but remain 100% identical once the city name is normalised.
  - *Fix:* Apply fixes/02 (Chandler instance) per city, changing URL slug, city name and page title. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Rich Results Test detects a breadcrumb on each location page.
- **[Low] LocalBusiness address has no street; several recommended properties absent**: PostalAddress has only Chandler, AZ, US; no streetAddress, postalCode, geo or priceRange. Google lists address as required, and a locality-only value may limit local business eligibility.
  - *Fix:* Add street/postal code only if the business publishes a real staffed address. Otherwise keep locality and areaServed and manage the service area in Google Business Profile. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Rich Results Test on home shows no errors.
- **[Low] Service breadcrumbs skip the /services level**: BreadcrumbList on service pages is Home > Service; /services exists.
  - *Fix:* Use Home > Services > <Service>. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Three ListItems on each service page.
- **[Low] Logo and images hosted on a third-party CDN; logo file is oversized**: logo and image are on vibe.filesafe.space. Third-party hosting is valid if crawlable (the logo returns 200). The logo is 4167x4167 and 952 KB, and is a different file from the header logo.
  - *Fix:* Optionally serve a smaller logo from riggscustom.com at a stable URL; add 16:9 and 4:3 business images (current one is 3:4 only). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Logo URL returns 200 and is at least 112x112.
- **[Info] FAQPage on home and 6 service pages**: Valid JSON; questions are visible and answers appear on click (checked on home and flooring). Google retired FAQ rich results for all sites on 2026-05-07, so there is no SERP benefit.
  - *Fix:* No action needed; keep answers in sync with the page, or remove. Any AI-search benefit is unconfirmed. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Answers match visible accordion text.

### Performance (CWV) (72/100)

**What works:** Mobile lab LCP down from 5.9-106 s to 2.3-3.1 s; page transfer under 0.8 MB; Lab CLS 0 on all tested pages; Desktop unthrottled lab LCP 0.70-1.12 s; JS, CSS and images cached 1 year (immutable for /assets); images on Cloudflare cache HIT; Text assets gzip-compressed; JS about 163 KB and CSS about 15 KB transferred

- **[High] Browsers receive an empty client-rendered shell; prerendered HTML goes to other clients**: Requests with 'Sec-Fetch-Dest: document' (real browsers) get a 2,937-character shell for /about with no <h1> and about 206 characters of text, then must download /assets/index-C_u-luQ2.js (163 KB transferred) before content and hero are discovered. Requests without that header (curl, a Googlebot UA string) get a 20,585-byte prerendered document. So the saved raw corpus is not what visitors receive. LAB mobile: TTFB 0.23-0.43 s, FCP 1.7-2.1 s, hero request starts at 1.6-1.7 s. Real Googlebot behaviour was not observed.
  - *Fix:* Serve the prerendered/SSR HTML to all visitors if the platform allows (ask GoHighLevel support); otherwise add a hero preload to the shell. Keep bot and user content equivalent. · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* curl -H 'Sec-Fetch-Dest: document' returns an H1 and body text
- **[Medium] Mobile LCP is borderline on three of four tested pages (lab)**: Re-check 3 LAB median of 3, mobile throttled (4x CPU, 150 ms RTT, 1.6 Mbps, 360x640): / 2.3 s, /services/kitchen-remodeling 3.0 s, /locations/mesa 2.9 s, /gallery 3.1 s (first audit: 5.9 s, 8.9 s, 9.8 s, 106.2 s). CLS 0. Page transfer 0.37-0.78 MB (first audit about 28 MB on /). Lab only; no field data.
  - *Fix:* Serve the hero at r_480/r_640 on phones (sizes=100vw at DPR 3 picks r_1600), keep fetchpriority=high, and defer the chat widget until interaction. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Mobile LCP at or under 2.5 s in PSI lab and CrUX p75 once data exists
- **[Medium] Oversized icons, logo, favicon and chat avatar**: Instagram icon 2000x2000 PNG 1.24 MB; favicon 4167x4167 PNG 952 KB; logo 4167x4167 PNG 571 KB; Google badge 2000x2000 PNG 283 KB; a 2.0 MB chat avatar PNG (assets.cdn.filesafe.space, referenced in prerendered HTML; widget blocked in lab). Re-check 3: content photos and icons now go through the image service; the favicon (4167px PNG via rel=icon) and a 2.0 MB PNG on assets.cdn.filesafe.space are still originals. Re-check 5: the favicon is now a 32px resized PNG and the 2.0 MB chat-avatar PNG is no longer in the page HTML.
  - *Fix:* Use SVG or PNG/WebP at about 2x display size (each a few KB to tens of KB); favicon 48-180 px; avatar 96 px. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Each icon/logo under 30 KB
- **[Info] Third-party widgets not measured**: widgets.leadconnectorhq.com (chat/form, on tested pages) and links.riggscustom.com (review widget, /) were blocked by the sandbox proxy. Their main-thread, LCP, CLS and INP cost is excluded.
  - *Fix:* Re-run PSI/DevTools from an unrestricted network; load chat on interaction or after load if it is costly. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* PSI run with widgets loading
- **[Info] No field data; INP not assessed**: PSI API returned 429 (daily quota) on the single attempt; CrUX was not obtained. INP needs real interactions. Lab long tasks on mobile totalled a median 117-350 ms, a proxy only.
  - *Fix:* Check Search Console Core Web Vitals and PSI field data with an API key. · *Effort:* Low · *Surface:* Off-Site Accounts
  - *Verify:* PSI/CrUX shows p75 LCP, INP, CLS or reports insufficient data
- **[Info] HTML compression is gzip only**: With Accept-Encoding br,gzip the server returned gzip for HTML, JS and CSS. Transfer sizes are small, so gain is minor.
  - *Fix:* Enable Brotli if the host exposes it. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* content-encoding: br

### AI Search Readiness (69/100)

**What works:** llms.txt published (200, text/plain) with services, areas and contact facts; Server-rendered HTML: page text and JSON-LD are present without JavaScript; robots.txt allows all crawlers including OAI-SearchBot, Claude-SearchBot, PerplexityBot; homepage returned 200 and identical size to curl requests with AI bot user-agent strings (indicative only, not from real bot IPs); Consistent phone (480) 463-6651 and ROC #359112 across pages; Named founder with a specific biography; One H1 per page; service pages have question-style FAQs with short direct answers and matching FAQPage JSON-LD; Images have alt text; No hidden AI-directed instructions seen in the text reviewed; Content is present in server HTML.

- **[High] Brand is not surfaced for brand or local queries in the proxy check**: 0 of 6 queries named the business or cited riggscustom.com (see queries). Brand queries returned similarly named firms (Riggs Construction, Riggs Restoration & Remodeling in Mesa, Riggs Custom Builders in Greenville SC). A supplementary search with the exact quoted name did find the site.
  - *Fix:* Build corroborating third-party profiles (Google Business Profile, BBB, Yelp, Houzz, Facebook, Instagram) with identical name, phone, address policy and URL; use the full name 'Riggs Custom Renovations' consistently. No change guarantees AI mentions. · *Effort:* High · *Surface:* Off-Site Accounts
  - *Verify:* Re-run the same 6 queries on 2027-01-28
- **[High] Experience and volume claims are not reconciled with the license record surfaced off-site**: Site says '15+ Years Experience' and 'Hundreds of Projects'; about page says Tanner started in construction at 15 and spent 8 years in project management (personal experience, not company age). A third-party directory (designingidea.com, seen via search summary, not fetched) reports 'AZ licensed since 2025', CR-61, expiring 2027-05-31. TO CONFIRM.
  - *Fix:* Owner to verify with AZ ROC; word claims precisely (e.g. founder's years in construction vs company founding year) and only publish project counts that can be substantiated. Confirm the license class covers the advertised full-home and commercial work. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Claims match AZ ROC record and owner documentation
- **[Medium] Location pages are templated with little city-specific information**: About 55% of sentences are identical between any two location pages; e.g. 'historic neighborhood or newer development' boilerplate is city-swapped. Little unique, citable local fact. Re-check 2: pages grew to 661-680 words but remain 100% identical once the city name is normalised.
  - *Fix:* Add real local content per city (completed projects with photos, permit process links, neighborhoods actually served). Consolidate pages that cannot be differentiated. · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* Each city page has unique project and process facts
- **[Medium] Little quotable, specific information for buyer questions**: No page gives price ranges, cost drivers, or process steps; the only concrete numbers found are timelines (bathroom 3-4 weeks, kitchen 6-8 weeks), a 2-year labor warranty, 24-hour reply and ROC number. The longest paragraphs are 50-96 words and most H2s are slogans rather than questions. The cost query was answered by other firms and marketplaces.
  - *Fix:* Add direct-answer sections (40-60 word answer first) for cost, timeline, permits and warranty on service pages, using the company's own confirmed data. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Service pages answer cost and permit questions with owner-verified figures
- **[Medium] Absolute and superlative claims**: 'guarantees your shower will never leak' (bathroom FAQ and JSON-LD) alongside a 2-year labor warranty; 'leading kitchen remodel contractor' and 'premier remodeling contractor' with no support.
  - *Fix:* Replace with verifiable statements (waterproofing system used, warranty terms). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* No unqualified guarantee or unsupported ranking claim
- **[Low] No authorship or dates**: No datePublished/dateModified in any raw page; sitemap has no lastmod. The founder is named (Tanner Riggs), which is a strength. Person has no sameAs or job title.
  - *Fix:* Add Person jobTitle/url to the founder node and accurate dateModified/lastmod. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Founder node and lastmod present
- **[Low] No video or off-site proof of work found**: No YouTube channel or video embed observed; reviews widget is an iframe (home.html, links.riggscustom.com) whose content is not in server HTML. Images have alt text.
  - *Fix:* Publish real project walk-through videos and link them; keep key review text in HTML with true attribution. · *Effort:* High · *Surface:* Off-Site Accounts
  - *Verify:* Video profile exists and is linked
- **[Low] Instagram link carries a tracking parameter**: The site links instagram.com/riggscustomreno?fbclid=...
  - *Fix:* Use the clean profile URL. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* No fbclid in links
- **[Low] [P1] Unknown URLs return HTTP 200 (soft 404)**: /zz-no-such-page-7f3a, /zz/deep/x, /about.md and /index.md return 200 text/html, 2887 bytes: the empty app shell with homepage title and canonical. Paths with .txt/.json return a real 404 (8619 bytes). Re-check 3: unchanged. Re-check 4 (2026-12-29): half fixed. In a browser the page now renders "Page not found" / "Thanks!" with <title> updated and meta robots "noindex, follow". But the prerendered HTML served to Googlebot and other crawlers is unchanged: homepage title, robots "index, follow", canonical to https://riggscustom.com/, HTTP 200. The prerender layer must output the same title and noindex (and ideally a 404 status). Re-check 5: prerendered HTML still unchanged. Re-check 8 (2026-12-30): mostly fixed. A new inline <head> script runs before the app boots and, for /thank-you and any path outside the 23 public routes, sets meta robots to "noindex, follow" and the correct title; the app then removes the canonical. Google renders JavaScript, so it should now see noindex. Remaining: the raw HTML still says "index, follow" with a canonical to / before the script runs, and the status is still 200 rather than 404.
  - *Fix:* Serve status 404 for unknown extensionless routes, keeping /thank-you and other real client routes working. · *Effort:* Medium · *Surface:* Hosting/DNS
  - *Verify:* curl -I a random path returns 404.
- **[Low] [P2] Service and SMS checkboxes are 16x16 px**: 8 checkboxes on /contact measure 16x16 at 1366px and 390px (below the 24x24 WCAG 2.2 AA size). They are named and have clickable labels, which mitigates this. The at-least-one-service rule is enforced only in JavaScript via a toast, with no required state in the tree.
  - *Fix:* Enlarge to 24px, group them in a fieldset with a legend stating 'choose at least one', and add autocomplete tokens (given-name, family-name, email, tel, address-level2). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Box size and tree show group and requirement.
- **[Low] [P2] Heading levels skip**: Saved HTML: skips h1 to h3 and h2 to h4 on most templates (contact: h1,h3,h2,h4...). Small eyebrow labels are marked h3 before the section h2 (home: 'Meet The Owner' h3 then 'Tanner Riggs' h2).
  - *Fix:* Make eyebrow labels non-heading text and use h2 then h3 in order. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* No level jumps greater than one.
- **[Info] [P2] No robots.txt policy specific to AI agents and no Content-Signal**: robots.txt (160 bytes, 200) has Googlebot, Bingbot, Twitterbot, facebookexternalhit and * groups, all Allow: /. No AI tokens, Content-Signal or Sitemap line. Everything is allowed, so this is an unstated preference, not a block.
  - *Fix:* Owner decides the training preference; if wanted, add Content-Signal inside each group (policy/draft, checked 2026-09-23) and a Sitemap line. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* curl /robots.txt.
- **[Info] [P3] Markdown delivery, ai-catalog.json, /.well-known files and WebMCP not present**: Accept: text/markdown returns text/html; no Vary: Accept. ai-catalog.json, agent-card.json, agent.json, api-catalog, mcp.json, mcp/server-card.json, ucp, security.txt and OAuth metadata all 404. No modelContext or toolname in saved HTML or the JS bundle. These are opportunities; the site exposes no agent resources that need a catalog. WebMCP and ai-catalog are drafts/proposals (checked 2026-09-23).
  - *Fix:* No action needed now. A WebMCP estimate-request tool is a later option only after the P0/P1 form items, with human confirmation before sending. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Re-probe the paths.

### Images (70/100)

**What works:** Gallery photos now have specific alt text; several photos have descriptive file names; Favicon now served as a small resized PNG; Every content photo is served as resized WebP with srcset (480/828/1600), width/height and lazy loading below the fold; Hero image preloaded with fetchpriority=high; All 273 <img> instances in the rendered corpus have non-empty alt text.; Images served over HTTPS with cache-control public, max-age=31536000.; <img> tags are present in server HTML, so content images are crawlable.; og:image and twitter:card are set; real project and owner photos are used.

- **[High] Resized WebP copies still carry the photos' GPS location**: 17 of 43 photos served through images.leadconnectorhq.com (r_828 WebP) keep the GPS EXIF block of the original iPhone photo. The original files on vibe.filesafe.space are unchanged and still publicly reachable. Coordinates were not read. Re-check 4: unchanged (17 of 43 served photos; same 49 files). Re-check 5 (2026-12-30): all 17 photos were re-uploaded under new files (12 on the GoHighLevel media library with descriptive names such as bathroom-after-homepage.jpg, 5 on vibe.filesafe.space), but every new copy still carries GPS EXIF, so the location was not removed before upload. The 17 old original files still return HTTP 200 and are publicly reachable. Coordinates were not read. Re-check 8: unchanged (17 served photos still carry GPS; old originals still public).
  - *Fix:* Re-export the affected photos without location data, upload them, swap them in, and delete the originals from the media library. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* 0 served images with an EXIF GPS IFD
- **[Low] Icons and logo are vastly oversized PNGs**: Instagram icon 2000x2000, 1.24MB (on all 23 pages); logo 4167x4167, 571KB (rendered 112px); Google icon 2000x2000, 283KB; commercial PNG 1200x1200, 1.56MB. 240px WebP versions of Instagram and logo are 5KB and 11KB. Re-check 3: logo and social icons now served resized; the favicon and a 2.0 MB PNG (assets.cdn.filesafe.space) remain originals. Re-check 5: the favicon is now a 32px resized PNG and the 2.0 MB chat-avatar PNG is no longer in the page HTML.
  - *Fix:* Use SVG for icons; export logo at about 240px. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Each icon/logo under 20KB.
- **[Low] Alt text is keyword-stuffed or generic**: Service and home alts prefix search phrases with other cities, e.g. 'shower remodel gilbert az - Spacious modern bathroom design' and 'whole home remodel scottsdale az - ...' (the photo location is unverified). /gallery uses 'Bathrooms Remodel' 15 times. Re-check 5: gallery photos now have specific descriptions (24 unique of 27); decorative and background images still use empty alt.
  - *Fix:* Describe what each photo shows; name a city only if the project was there (TO CONFIRM per photo). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* No 'keyword az -' prefixes; gallery alts unique.
- **[Low] OG image is one portrait photo for every page**: og:image db854542 is 1536x2048 (3:4), 233KB; social cards crop to about 1.91:1. No og:image:width/height.
  - *Fix:* Create 1200x630 images, per service where possible. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* og:image is 1200x630 and differs on service pages.
- **[Low] UUID filenames and no image sitemap entries**: Image URLs are UUIDs on vibe.filesafe.space (third-party host) and sitemap.xml has no image entries.
  - *Fix:* Use descriptive filenames if the builder allows; add image sitemap entries. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* sitemap.xml lists image:loc entries.

### Supplementary

### Local SEO (42/100)

**What works:** Phone (480) 463-6651 is consistent in visible HTML (tel: links) and schema on all pages.; ROC #359112 shown consistently in header and footer.; Contact page lists all 8 service cities and Mon-Fri 8-5 hours matching schema.; 6 dedicated service pages with Service schema and self-canonicals.; Every location page has many internal links (48 edges each in internal_link_edges) and a unique title.; Owner story with named founder; before/after imagery.

- **[High] Location pages are city-swap duplicates (doorway pattern)**: After replacing the city name, main content of all 8 location pages is 100% line-identical (difflib, every pair). Includes generic 'historic neighborhood' and 'building codes' claims; 668-685 words each.
  - *Fix:* Rewrite with real local evidence: completed projects and photos, real reviews, city permit office and process, neighborhoods actually served. Keep only cities where this can be shown; noindex or merge the rest. · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* City-normalised similarity between any two pages is well below 100% and each has unique project content.
- **[High] '5.0 Rating' and BBB accreditation badges are unsubstantiated on page**: Home hero shows a Google logo with '5.0 RATING' and no count or date, and a BBB 'Accredited Business' badge (screenshots/homepage-desktop.png). Google profile and BBB could not be fetched, so both are TO CONFIRM.
  - *Fix:* Confirm current rating and accreditation. Show rating with count and as-of date and link to the source, or remove. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Claim matches the live profile.
- **[High] Google Business Profile not verifiable and weakly connected**: Only a short link maps.app.goo.gl/92hUmzPyTTKjybxw6; no Maps embed, place ID or 'leave a review' link. A LeadConnector review widget iframe (links.riggscustom.com/reputation/widgets/review_widget/...) is on home only; its content was not loaded or checked. Category, rating, count, posts, photos and service area are unknown.
  - *Fix:* Owner: confirm the profile is verified, primary category (candidate: Remodeler; extra categories such as Kitchen remodeler and Bathroom remodeler, TO CONFIRM availability), service areas, hidden address, hours, services, photos; add the profile URL to sameAs. · *Effort:* Medium · *Surface:* Off-Site Accounts
  - *Verify:* Profile checked in GBP dashboard; sameAs contains its URL.
- **[High] No review generation or recency signals**: /testimonials has 4 undated quotes with no source links; no review-request link anywhere. Rating, count, velocity and response rate unmeasured.
  - *Fix:* Request reviews after each project on a steady cadence, reply to all, add a review link; do not gate or incentivise. · *Effort:* Medium · *Surface:* Off-Site Accounts
  - *Verify:* Review link live; new reviews and replies visible on GBP.
- **[Medium] Experience claims are unclear**: '15+ Years Experience' (home) sits beside '8 years of dedicated project management' (home, about); 'started in construction at age 15' may reconcile them. 'Hundreds of Projects' is unquantified. TO CONFIRM. (The '18+ years' in terms is a minimum user age, not an experience claim.)
  - *Fix:* State one explanation, e.g. owner's total trade experience versus years in project management and company founding year (TO CONFIRM). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* One consistent statement across home and about.
- **[Medium] Licence, bond and insurance claims lack verification links**: ROC #359112 and 'Licensed, Bonded & Insured' are consistent site-wide, but status, licence class and legal name are unverified (ROC host unreachable). No class, insurer or lookup link shown. Commercial renovation is advertised; whether the class covers it is TO CONFIRM.
  - *Fix:* Verify on the Arizona ROC contractor search; publish licence class and a lookup link. · *Effort:* Low · *Surface:* Off-Site Accounts
  - *Verify:* ROC lookup shows Active, matching name and class.
- **[Medium] Warranty and permit handling are thinly documented**: A '2-Year Labor Warranty' is claimed with no terms page. Location FAQ 'Do you handle the permitting process in <city>?' has an empty answer container in the DOM (accordion closed), and no location page has FAQ text crawlable.
  - *Fix:* Publish warranty terms and a permits section per city (TO CONFIRM actual practice); render accordion answers in the HTML. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Answer text present in raw HTML.
- **[Medium] Citation footprint unconfirmed; BBB listed under Tempe**: Site and schema say Chandler; BBB profile URL is under /az/tempe/. Could be legal or mailing address (TO CONFIRM). Yelp, Houzz, Angi, Nextdoor, Apple Business Connect and Bing Places are not linked and could not be checked; absence is not established.
  - *Fix:* Check the BBB address and either correct it or document why it differs; claim or audit the other listings with identical name, phone, email and URL. · *Effort:* Medium · *Surface:* Off-Site Accounts
  - *Verify:* Listing sheet shows matching NAP for each directory.
- **[Medium] LocalBusiness schema is generic and inconsistent**: Type HomeAndConstructionBusiness; name is '...LLC' on home/services and without LLC on location pages under the same @id; location nodes lack areaServed and email; sameAs lists only BBB; no priceRange.
  - *Fix:* Use GeneralContractor, one consistent node (name matching GBP), areaServed on all, sameAs for BBB, Facebook, Instagram, GBP; add license via identifier (ROC 359112, TO CONFIRM). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Schema validator shows one consistent entity.
- **[Medium] Portfolio gallery lacks project context**: /gallery: 224 words, 19 'View Project' tiles labelled only by category. Home featured projects name cities (Gilbert, Chandler, Scottsdale, Mesa) without detail.
  - *Fix:* Add project pages with city, scope, before/after and real client quote; link from matching location and service pages. · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* Location pages link to at least one local project.
- **[Info] No streetAddress or geo in schema**: Address is locality and region only. This suits a service-area business that hides its address, though Google's LocalBusiness rich result expects a full address.
  - *Fix:* Do not publish a home address just for schema; keep areaServed. Add streetAddress/geo only if it is a public, staffed location matching GBP. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Matches GBP address visibility.

_seo-maps not run (no DataForSEO); GBP, BBB and ROC records not reachable from the sandbox._

### Search Experience (SXO) (51/100)

**What works:** Kitchen and bathroom Chandler pages are the right type (dedicated service pages with H1 matching service plus city).; Timelines answered on-page (kitchen 6-8 weeks, bathroom 3-4 weeks) and the bathroom FAQ names a waterproofing system (Schluter-Kerdi).; ROC #359112, licensed/bonded/insured and tap-to-call appear at the top of pages; free estimate CTA is repeated.; Owner story with family photo, 2-Year Labor Warranty claim, four named testimonials with city and project type, before/after sliders on home.; Contact page states a 24-hour reply and business hours.

- **[High] No page matches 'bathroom/kitchen remodel Gilbert' or 'Mesa' intent**: Sampled results for these queries are directory/lead-match pages plus service-by-city contractor pages (phxhomeremodeling.com/bathroom-remodeling/gilbert-az/, /bathroom-remodel/mesa-az/) and city project write-ups. Riggs service pages are titled and headed for Chandler only; /locations/gilbert and /locations/mesa target generic 'Home Remodeling' and canonicalize to the homepage.
  - *Fix:* Fix canonicals first. Then deepen the Gilbert and Mesa pages with kitchen and bathroom sections holding real local projects, permit notes and price/timeline information. Add separate service-by-city pages only where there is genuinely unique project proof (the current location pages already share about 55% of sentences). · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* Gilbert and Mesa URLs self-canonicalize and each names at least one real local project with scope and photos.
- **[High] No pricing or budget information anywhere**: No rendered page contains a dollar amount. Cost is a recurring theme in the sampled results (This Old House, ConsumerAffairs, Block Renovation, competitor cost page). Site says 'transparent pricing' but shows none.
  - *Fix:* Add a 'What affects the cost' block with owner-supplied starting ranges by scope (TO CONFIRM; do not copy third-party figures), and a short FAQ answer on estimates and payment/financing (TO CONFIRM). · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Kitchen and bathroom pages have a cost section with owner-approved ranges or drivers.
- **[High] Portfolio does not prove the local, per-project claims**: /gallery has 24 img elements and filter tabs but its tiles read only 'View Project' plus a category: no city, scope, duration or description. Home 'Featured Projects' shows Gilbert/Chandler/Scottsdale/Mesa labels that all link to the generic /gallery. Bathroom-heavy grid with few kitchens.
  - *Fix:* Publish 3-6 project write-ups (city, scope, before/after, duration; price band if the owner agrees) and link them from the matching service and city pages. Cities and details TO CONFIRM. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Each featured project link opens its own detail view with city and scope.
- **[High] Service pages lack process, project proof and local reviews**: /services/kitchen-remodeling (862 words) and /services/bathroom-remodeling (782) list inclusions, problems and 3 FAQs, but show no step-by-step process, no before/after, no visible testimonials and no permit information. Before/after sliders exist only on the homepage.
  - *Fix:* Add to each: numbered process (consult, design, selections, permits, build, walkthrough; TO CONFIRM), before/after pair, one matching attributed review, permit/HOA FAQ. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Process section, project photos and a review are visible on both pages.
- **[Medium] Booking path is a single long form**: Service-page CTAs link to /contact; the form asks first name, last name, email, phone, city, service and project description (all required) plus an SMS consent line. No date/time booking option seen. Office hours Mon-Fri 8-5 only.
  - *Fix:* Embed a shorter form (name, phone, city, service) on service and city pages, make description optional, and consider a consultation-time picker. Keep tap-to-call next to it. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Submit test lead from a service page without navigating away.
- **[Medium] Trust signals are inconsistent for a verifying buyer**: Experience appears as '15+ Years', '8 years' and '18+ years'; two emails, with header text info@ linking to the gmail address; '5.0 Rating' shows no review count; BBB profile lists Tempe while schema says Chandler. All TO CONFIRM.
  - *Fix:* Settle one experience statement that distinguishes owner from company, one email, show review count and source, and link the ROC number to the AZ ROC lookup. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Same figures on home, about and terms; mailto matches visible text.
- **[Medium] Third-party profiles own most of the first page**: Directory/marketplace results (Angi, HomeAdvisor, Thumbtack, Houzz, BBB, HomeGuide) make up most sampled results for all four money queries. Riggs did not appear in any sampled result set (sample is not a rank measurement).
  - *Fix:* Claim or complete Houzz, BBB, HomeGuide/Thumbtack, Yelp and Google Business Profile with matching name/phone and real project photos. Check which profiles already exist first. · *Effort:* Medium · *Surface:* Off-Site Accounts
  - *Verify:* Profiles exist with identical name, phone and website.
- **[Low] 'East Valley' is not in the home title or H1**: Home title and H1 say 'Home Remodeling Contractor Chandler AZ'; East Valley appears only in body and footer copy.
  - *Fix:* Add 'East Valley' to the H1 subhead or a services H2; keep Chandler in the title. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* H1 area or H2 contains 'East Valley'.

### Visual / Mobile

**What works:** H1 and 'Get A Free Estimate' CTA are above the fold on homepage desktop (1440x900) and mobile (390x844), and on kitchen and Mesa mobile (screenshots/*.png).; Sticky header on all viewports; desktop header carries a 'Get A Free Estimate' button and top-bar phone link; mobile has a fixed 56x56 tap-to-call button.; Body text is 16-20px; no sub-16px text measured on the four captured pages.; Mobile menu exposes all sections plus an estimate button; primary CTAs are 48-58px tall.; Lab CLS near zero (0.003 desktop, 0 mobile); no horizontal overflow on homepage at 390/768/1366/1440.

- **[Medium] Cookie banner covers the mobile hero CTAs on first visit**: The consent card is 358x372px (about 44% of a 844px screen) and hides both hero buttons (screenshots/homepage-mobile-consent-banner.png). On service/location pages it spans y=498-870.
  - *Fix:* Use a compact bottom bar on mobile (short text, buttons in a row). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* At 390x844 the hero estimate button is fully visible with the banner open.
- **[Low] Mobile shows no phone number or sticky estimate CTA**: The top bar with the number is hidden on mobile; only an unlabeled round phone icon persists. No estimate button stays on screen while scrolling pages that are 11,000-18,000px tall.
  - *Fix:* Add a two-button sticky bottom bar: 'Call' and 'Free Estimate'. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Both actions visible at any scroll depth at 390px.
- **[Low] Oversized mobile header**: Header is 119px (112px logo), about 14% of a 844px viewport, and stays fixed while scrolling.
  - *Fix:* Reduce logo to about 56-64px on mobile. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Header height <= 80px at 390px.
- **[Info] Footer text links are 20px tall**: Service and area links are 20px high. They likely pass WCAG 2.2 2.5.8 via the spacing exception (38px vertical pitch) but are below the 48px usability guideline.
  - *Fix:* Add vertical padding to reach 44-48px. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Footer link box height >= 44px.

**Backlinks:** Not run: no Moz/Bing credentials and Common Crawl hosts blocked by sandbox network policy.

**Lab CWV medians (Playwright approximation, ms):**

| URL | Profile | LCP | FCP | TTFB | CLS | Long tasks |
|---|---|---|---|---|---|---|
| / | mobile | 5876 | 2080 | 225 | 0 | 1 |
| / | desktop | 700 | 512 | 139 | 0.0038 | 1 |
| /gallery | mobile | 106180 | 1712 | 303 | 0 | 1 |
| /gallery | desktop | 1116 | 472 | 130 | 0 | 0 |
| /locations/mesa | mobile | 9776 | 1852 | 277 | 0 | 1 |
| /locations/mesa | desktop | 824 | 584 | 185 | 0 | 0 |
| /services/kitchen-remodeling | mobile | 8892 | 2124 | 433 | 0 | 1 |
| /services/kitchen-remodeling | desktop | 696 | 500 | 102 | 0 | 0 |

_LAB approximation (Playwright Chromium via sandbox egress proxy), NOT field/CrUX data, not Lighthouse. widgets.leadconnectorhq.com (chat widget) and other hosts blocked by proxy, so third-party cost is under-counted._

Screenshots: [`screenshots/`](screenshots/) (desktop and mobile above the fold). Raw specialist findings: [`findings/`](findings/).
