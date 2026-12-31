# SEO Audit: fourwallselectric.com

**Date:** 2026-12-31 · **URL:** https://fourwallselectric.com/ · **Business type:** Local residential electrician (service-area business), Glendale AZ and the West Valley / North Phoenix

## 1. Executive Verdict

**SEO Health Score: 61/100**

Four Walls Electric has a well-built website: every page has its own title, a single clear heading, a correct self-referencing canonical, consistent phone, email and ROC licence number, a clear $189 diagnostic price, and pages that search engines and AI tools can read in full. The score is held back by a handful of fixable issues: a broken 'Service Areas' link on 21 pages, made-up addresses that load a page instead of 'not found', town pages and a review block that repeat the same text, and very large photos. Fixing the first-week items should lift the score into the high 60s; rewriting the town pages with real local jobs is the step that pushes it past 70.

**Top blockers**

1. The 'View All Service Areas' link on 21 pages (and every town page breadcrumb) goes to /service-areas/, a page that doesn't exist; it shows '404' to visitors but tells Google it is a normal page. Any made-up address does the same (technical, sitemap, schema)
2. The 9 town pages are mostly the same text with the town name swapped, and the same 35-review block is pasted on 21 pages, so Google sees little unique content (content, local, sitemap)
3. Images are full-size originals: the homepage downloads about 16 MB and the Our Work page takes about 15 seconds to show on a slow phone (performance, images)
4. 11 project photos still contain the GPS location where they were taken, which can reveal customers' homes (images)
5. The /ai-info/ page tells AI assistants what to say about the business, which search engines treat as manipulation; remove it (content, geo)
6. 'Free Quote' and 'Free Consultation' sit next to a $189 diagnostic fee, and directory listings show a different address and hours from the website (sxo, geo, local)

**Quick wins (this week)**

- Fix the broken 'View All Service Areas' link: create a real /service-areas/ page listing the 9 towns (or point the 21 links and the 9 city breadcrumbs to /#service-areas)
- Return a real 404 (or noindex) for unknown URLs, and 301 old URLs such as /panel-upgrades, /about-3 and no-slash variants (/about to /about/)
- Strip GPS location data from the 11 project photos, re-upload them and delete the originals
- Compress and resize images: serve WebP at display size through the image resizer (images.leadconnectorhq.com), shrink the 593 KB icon, add width/height
- Remove the 'Guidance for AI Assistants' instructions from /ai-info/ and llms-full.txt; keep the plain business facts
- Align offers: replace 'Free Quote' / 'Free Consultation' with wording that matches the $189 diagnostic (credited toward the repair)

## 2. Coverage & Data Limitations

| Item | Value |
|---|---|
| Pages crawled / HTML pages | 31 / 31 (crawl complete) |
| Sitemap URLs | 30 |
| Data sources used | curl prerendered HTML and headers (via proxy), Playwright render (system, via proxy), page_checks.py --file, content_quality.py, metadata_template.py, Playwright lab CWV approximation, WebSearch, EXIF presence check (GPS, C2PA) |
| Unavailable | GSC, GA4, CrUX, PageSpeed Insights (429, keyless quota), DataForSEO, Moz/Bing backlinks, Lighthouse, bundled fetch/render/crawl scripts (no local DNS), Lead form iframe (link.leadmastermedia.com), Housecall Pro booking, Google Tag Manager, maps embed (blocked hosts), Google Business Profile, Yelp, BBB, ROC record (not reachable) |

- Audit ran in a cloud sandbox without local DNS: bundled claude-seo fetch/render/crawl scripts could not run; the corpus was built with curl and system Playwright through the session HTTPS proxy.
- Pages were rendered with system Playwright, whose default launch on this container runs Chromium without its sandbox.
- The site sends browsers an empty client-rendered shell and sends curl/Googlebot prerendered HTML. The two versions were compared on all 31 URLs and match; confirm what Google receives with Search Console URL Inspection.
- The lead form (link.leadmastermedia.com iframe), Housecall Pro booking, Google Tag Manager and the maps embed were blocked hosts and were not tested.
- No Core Web Vitals field data (no CrUX/GSC; PSI returned 429). Performance figures are a throttled Playwright lab approximation; INP not measured.
- No GSC/GA4 data: visibility is inferred from WebSearch, which is not a geolocated Google rank check; keyword volumes and difficulty are null by design.
- Google Business Profile, Yelp, BBB, BuildZoom and the ROC licence record could not be opened; off-site facts come from search snippets and are marked TO CONFIRM.
- Photo checks report only whether GPS or AI-generation metadata is present; coordinates were not read or stored and downloads were deleted.
- Backlink profile not assessed.
- Local SEO, SXO, Visual/Mobile, Agentic and Sitemap results are supplementary and not part of the weighted health score.

## 3. Weighted Score Breakdown

| Category | Weight | Score | Weighted | Top takeaway |
|---|---|---|---|---|
| Technical SEO | 22% | 66 | 14.5 | Site-linked /service-areas/ does not exist (renders a 404, returns 200) |
| Content Quality | 23% | 54 | 12.4 | One 1,243-word testimonial wall is repeated on 21 pages |
| On-Page SEO | 20% | 72 | 14.4 | Three pages compete for 'electrician Glendale AZ' |
| Schema / Structured Data | 10% | 68 | 6.8 | City page breadcrumbs point to a 404 page served with HTTP 200 |
| Performance (CWV) | 10% | 55 | 5.5 | Unoptimised original images (PNG photos, 593 KB icon shown at 24 px) |
| AI Search Readiness | 10% | 56 | 5.6 | Third-party listings conflict with the site on address, hours and offers |
| Images | 5% | 40 | 2.0 | Project photos publish GPS location EXIF |
| **Total** | 100% |  | **61** |  |

Supplementary (not weighted): Local SEO **52**, SXO **60**, Visual/Mobile **74**, Sitemap **74**, Agentic **estimated 2/3 mobile, 3/3 desktop**.

## 4. Keyword Opportunities & Questions

_Data source: unmeasured: keyword_discover.py file mode (autocomplete disabled) + WebSearch observation. No measured tool: volume, difficulty and position are null. Difficulty and opportunity are qualitative. The domain did not appear in any result list returned by 12 WebSearch queries; this is not a Google rank measurement. Volumes, difficulty and positions are unmeasured (null)._

| Keyword | Intent | Opportunity | Action | Target URL |
|---|---|---|---|---|
| electrician glendale az | Transactional | High | Choose one primary (homepage already titled for Glendale); re-angle city page and blog | /electrician-glendale-az/ |
| same day electrician glendale az | Transactional | High | Add triage list, cutoff times and response details (TO CONFIRM) | /same-day-electrical-service/ |
| electrician north phoenix az | Transactional | Medium | Add North Phoenix jobs, photos and reviews | /north-phoenix-electrician/ |
| electrician peoria az | Transactional | Medium | Add local proof | /electrician-peoria-az/ |
| electrician surprise az | Transactional | Medium | Add local proof | /electrician-surprise-az/ |
| electrician sun city az | Transactional | Medium | Keep city page primary; re-angle blog | /electrician-sun-city-az/ |
| electrical panel upgrade glendale az | Commercial | High | Add cost factors, permit and utility steps (figures TO CONFIRM) | /electrical-panel-upgrades/ |
| panel upgrade cost glendale az | Commercial | High | Publish cost guide using owner-confirmed ranges | gap |
| federal pacific panel replacement sun city az | Commercial | High | Create page if the service is offered (TO CONFIRM) | gap |
| ev charger installation glendale az | Transactional | High | Add attic-run example, load calculation, APS rebate note (verify first) | /ev-charger-installation/ |
| ev charger installation peoria az | Transactional | Medium | Link the Peoria page to the EV page with a local example | /ev-charger-installation/ |
| why does my breaker keep tripping in summer arizona | Informational | Medium | Publish guide linking to /electrical-repair/ | gap |
| electrician service call fee phoenix az | Commercial | Medium | Explain what the $189 diagnostic includes on a pricing section | /electrical-repair/ |
| hot tub wiring electrician glendale az | Transactional | Medium | Add 240V/GFCI/disconnect and permit guidance | /pool-spa-electrical/ |
| whole home rewiring glendale az | Commercial | Medium | Add scope and timeline detail | /whole-home-rewiring/ |
| aluminum wiring repair glendale az | Commercial | Medium | Expand section; consider own page | /whole-home-rewiring/ |
| ceiling fan installation glendale az | Transactional | Medium | Keep | /lighting-ceiling-fans/ |
| recessed lighting installation glendale az | Transactional | Medium | Add recessed lighting section and heading | /lighting-ceiling-fans/ |
| whole house surge protector installation glendale az | Transactional | Medium | Keep | /whole-home-surge-protection/ |
| gfci outlet installation glendale az | Transactional | Low | Add switch and new-outlet headings | /outlets-switches/ |
| 30 amp rv outlet installation glendale az | Transactional | Medium | Add section if offered (TO CONFIRM) | gap |
| home inspection electrical repairs glendale az | Transactional | Medium | Add turnaround and report-to-quote process (TO CONFIRM) | /real-estate-electrical-repairs/ |

_Questions: question-mining fallback (live Google PAA not visible; questions inferred from WebSearch topics and site FAQs)_

| Question | Source | Target |
|---|---|---|
| How much does a panel upgrade cost in Glendale? | BOFU | /electrical-panel-upgrades/ |
| Why does my breaker keep tripping in summer? | TOFU | /electrical-repair/ |
| How much is an electrician service call in Phoenix? | BOFU | /electrical-repair/ |
| Do I need a permit for a panel upgrade in Glendale or Sun City? | MOFU |  |
| Are Federal Pacific or Zinsco panels safe? | MOFU |  |
| Do I need a panel upgrade to install an EV charger? | MOFU | /ev-charger-installation/ |
| Does APS offer a rebate for a home EV charger? | MOFU |  |
| What breaker and disconnect does a hot tub need? | MOFU | /pool-spa-electrical/ |
| Do I need a permit to wire a hot tub in Arizona? | MOFU |  |
| How do I verify an Arizona electrician license? | MOFU | /blog/trusted-electrician-glendale-az/ |

## 5. Competitor Snapshot & Content Gaps

_Selection: Organic businesses returned by WebSearch (US-only, not Google local pack) for core Glendale queries; directories and lead-gen pages excluded. parkerandsons.com and mrelectric.com could not be fetched (not in the session allowed network domains), so cells rest on result URLs, titles and search summaries only. "Not observed" does not mean absent._

Competitors: Mr. Electric (Phoenix Metro), Parker & Sons, Sun Valley Electrical (Glendale)

| Dimension | target | Mr. Electric | Parker & Sons | Sun Valley Electrical |
|---|---|---|---|---|
| Local landing pages | 9 city pages, 71-92% shared sentences | Glendale page plus many city EV pages (templated per search summary) | Glendale electrician page | not observed |
| Service depth | 11 service pages sharing template blocks | panel, breaker replacement and EVSE pages | not observed | panel, EV, generator, new construction |
| Educational content | 2 blog posts, both local-intent | summer breaker-trip blog (another market) | Arizona breaker-trip and power-outage posts | not observed |
| Review proof | claims 5.0 Google rating | not observed | not observed | 4.9 (271) as listed on Lantern, unverified |
| Pricing clarity | $189 diagnostic credited to repair | cites national panel cost range | not observed | not observed |
| Schema / tools / assets | Electrician, Service, FAQPage JSON-LD; thin /our-work/ | not checked | not checked | not checked |

| Gap | Competitors covering it | Site today | Recommendation |
|---|---|---|---|
| Panel upgrade cost, process and permits |  | partial | Cost guide with owner-confirmed ranges; link to panel page |
| Federal Pacific / Zinsco panels in older Sun City homes |  | none | If offered (TO CONFIRM), one page with identification photos from real jobs |
| Project proof with location and scope |  | thin: /our-work/ 152 raw words | Add captioned projects (panel, EV attic run, rewiring) and link from city pages |
| Summer breaker trips and AC circuits |  | partial | Arizona-specific guide linking to repair and dedicated circuits |
| EV charging: APS rebate, load calculation, permit |  | partial | Add to EV page; verify APS terms at source and date them |
| Hot tub wiring specification and permit |  | partial | Add to pool/spa page |
| Generator hookup / interlock / installation |  | none | Only if offered (TO CONFIRM) |
| RV / 30-50 amp outlet |  | review mention only | Section on dedicated circuits if offered (TO CONFIRM) |
| Nearby towns (Sun City West, Youngtown, El Mirage, Litchfield Park) |  | none | Do not add more templated city pages; differentiate existing nine first |

## 6. AI Search & Agentic Readiness

All search and AI crawlers are allowed in robots.txt, every page is prerendered so crawlers get the full text, and llms.txt and llms-full.txt are present and match the site. Weak points: the /ai-info/ page gives AI assistants instructions (an integrity risk), directory listings contradict the site's address and hours, there are few short self-contained answers, and blog posts have no dates or named author.

AI readiness score **56** · agentic Estimated 2/3 mobile, 3/3 desktop (Lighthouse not available) · llms.txt: Present (llms.txt 3.7 KB and llms-full.txt); facts match the site

| Crawler | Purpose | robots.txt | Edge HTTP |
|---|---|---|---|
| GPTBot |  | Allowed |  |
| ClaudeBot |  | Allowed |  |
| ChatGPT-User |  | Allowed |  |
| CCBot |  | Allowed |  |
| Bytespider |  | Allowed |  |
| Googlebot |  | Allowed |  |
| Bingbot |  | Allowed |  |

### Search & Entity Grounding Check (WebSearch Proxy)
Tested 2026-12-31, recheck 2027-01-30. _Point-in-time WebSearch check (US). LLM and search answers are non-deterministic and vary by model, session and location. This is directional evidence, not a ranking metric or a measurement of any assistant. Result text was summarized from search snippets._

| Query | Brand mentioned | Site cited | Sources seen |
|---|---|---|---|
| Four Walls Electric Glendale AZ |  |  |  |
| electrician Glendale AZ |  |  |  |
| panel upgrade Glendale AZ |  |  |  |
| EV charger installation Glendale AZ |  |  |  |
| Jason Walls electrician |  |  |  |
| Four Walls Electric reviews BBB Yelp ROC 359404 |  |  |  |

### Off-Site Entity Consistency
Canonical name: **Four Walls Electric LLC** · variants: Four Walls Electric, Four Walls

| Platform | Name | Phone | Address | Notes |
|---|---|---|---|---|
| Google Business Profile |  |  |  | Declared in sameAs. No profile surfaced in any WebSearch result. A share.google short link is not a stable profile identifier. Site claims 5.0 Google Rating; not verified. |
| Facebook |  |  |  | Did not surface in search. llms-full.txt gives a different URL, /fourwallselectric/. |
| Instagram |  |  |  | Declared in sameAs and llms-full.txt; did not surface in search. |
| BBB |  |  |  | Absence from search does not prove no listing exists. |
| Yelp |  |  |  | Unclaimed. Snippet: 3820 W Happy Valley Rd; weekdays 7-5 and Saturday 8-3 (site: Mon-Fri only). |
| Arizona ROC record |  |  |  | ROC site record not retrieved. BuildZoom shows #359404 Active, Specialty Dual. |
| Housecall Pro |  |  |  | Host blocked; no search result. |
| BuildZoom |  |  |  | Active licence; suite-numbered Happy Valley Rd address; no reviews there. |
| 602electric |  |  |  | Snippet: free estimates, emergency services; 5 stars / 23 reviews. |
| Nextdoor |  |  |  | Hours not seen. |
| BizProfile (state filing aggregator) |  |  |  | Different 85310 street address (not repeated here); formation date 2024-12-10. |

**Fact contradictions:**
- Address: site publishes only Glendale, AZ 85310; Yelp and BuildZoom show a suite-numbered W Happy Valley Rd address; the state-filing aggregator shows a different street address.
- Hours: site and llms-full.txt say Monday-Friday only (llms-full: closed weekends); Yelp snippet shows Saturday 8:00-15:00.
- Offers: 602electric snippet says free estimates and emergency service; site states a $189 diagnostic and no 24/7 service.
- On site: home process step 'Free Consultation' next to a $189 Service Call & Diagnostic, with no explanation of which is free.
- On site: Facebook URL in llms-full.txt (/fourwallselectric/) differs from sameAs and footer (profile.php?id=61577646056153).
- On site: '8+ Years Exp.' tile is unlabelled; About says roughly eight years in the industry BEFORE starting the company; aggregator shows formation 2024-12-10.

## 7. Top Copy-Paste Fixes

### Fix 1 – Broken "View All Service Areas" link (21 pages)

Problem: the link goes to `/service-areas/`, which shows "404 Page not found" but returns HTTP 200 with the homepage canonical. All 9 town page breadcrumbs also point there.

Fix (either):
- Create a real page at `/service-areas/` listing the 9 towns with a link to each town page and a short service-area summary, or
- Change every "View All Service Areas" link and breadcrumb to `https://fourwallselectric.com/#service-areas`.

Check: `curl -s https://fourwallselectric.com/service-areas/ | grep -i "<title>"` shows its own title.

### Fix 2 – Made-up URLs should say "not found"

Problem: `/this-page-does-not-exist/`, `/panel-upgrades` and `/about` (no slash) return 200 with the homepage canonical and "index, follow".

Fix: in the site builder, add 301 redirects:
```
/panel-upgrades  ->  /electrical-panel-upgrades/
/about-3         ->  /about/
/about           ->  /about/
```
and make the 404 page send `<meta name="robots" content="noindex">` with no canonical (return HTTP 404 if the platform allows).

### Fix 3 – Remove the AI instructions from /ai-info/

Delete the "Guidance for AI Assistants" section (the "Emphasize…", "Highlight…", "Mention…" list) from `/ai-info/` and `llms-full.txt`. Keep the plain facts (services, towns, ROC #359404, phone, hours, $189 diagnostic). See `fixes/05-copy-and-offsite.md`.

### Fix 4 – Shrink the photos

Serve photos through the image resizer at display size, e.g.
```
https://images.leadconnectorhq.com/image/f_webp/q_80/r_1200/u_<original image URL>
```
In testing this cut a 2.1 MB photo to about 65 KB. Re-save the 11 project photos without location data before uploading, then delete the originals from the media library.

### Fix 5 – One business entity in schema

Replace the separate `Electrician` and `Organization` blocks with the single entity in `fixes/01-organization-schema.jsonld` (answer its TO CONFIRM notes first).

## 8. Category Findings

### Technical SEO (66/100)

**What works:** robots.txt allows all crawlers, including AI crawlers, and declares the sitemap; Sitemap: 30 URLs, all 200 in the crawl; all prerendered and rendered canonicals are self-referencing and meta robots is index, follow; Prerendered content matches the rendered DOM; one H1 per page; https://www 301s to the apex; TLS connections succeeded with verification on; Width=device-width viewport, lang=en, no horizontal overflow on the mobile pages tested; No orphan sitemap URLs; internal links use trailing-slash absolute URLs; Hashed JS/CSS assets are compressed and cached for a year (immutable); page_checks on 7 sampled sitemap pages: no Critical or High findings

- **[High] Site-linked /service-areas/ does not exist (renders a 404, returns 200)**: 21 of 30 sitemap pages link to https://fourwallselectric.com/service-areas/ in both prerendered and rendered HTML, as a CTA inside <main> (about: 'Explore Our Service Areas'; electrical-repair: 'View All Service Areas'). Home does not link it. A browser visit renders H1 '404' / 'Page not found'. curl/Googlebot get HTTP 200, a 4,107-byte prerender of that 404 page with meta robots 'index, follow', the home title and canonical '/'. It is not in the sitemap.
  - *Fix:* Publish a real /service-areas/ hub (listing the 9 city pages, self-canonical, add to sitemap), or repoint the 21 CTAs to existing city pages or /contact/. A hub is preferable. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* curl -sA Googlebot https://fourwallselectric.com/service-areas/ shows a real H1 and self-canonical; browser shows no '404'.
- **[High] Soft 404: unknown URLs return 200, indexable, canonicalised to home**: /this-page-does-not-exist/ returns HTTP 200 (7,501 bytes) to curl and Googlebot UAs with the home title, meta robots 'index, follow' and canonical https://fourwallselectric.com/. In the browser it renders '404' with the same title, robots and canonical. Paths with a file extension (/favicon.ico, /missing.jpg, /indexnow.txt) do return a real 404.
  - *Fix:* Return HTTP 404 for unmatched routes (GHL AI Studio routing, or a Cloudflare Worker that checks paths against a route list). If the platform cannot set the status, make the not-found view emit noindex and remove the home canonical, in both the served HTML and the rendered DOM. · *Effort:* Medium · *Surface:* Hosting/DNS
  - *Verify:* curl -s -o /dev/null -w '%{http_code}' https://fourwallselectric.com/zzz-test/ returns 404.
- **[High] Nine city pages are near-duplicates (doorway risk)**: After replacing city names, pairwise shared sentences in prerendered main content are 89-96% (median 93%); words in sentences found on no other city page: Glendale 14%, Carefree 18%, the other seven 4-8%. All are below a 60% unique gate. The audit context's separate measure (71-92%, median 83%) is lower because of method, and points the same way. 9 pages is under the 30-page warning count.
  - *Fix:* Do not add more city pages. Give each kept page real local material (completed jobs, photos, permit or utility notes, local reviews) that is TO CONFIRM with the owner; consolidate and 301 any city with nothing specific to say. · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* Rerun the sentence comparison on main content; each city page reaches 60% or more unique.
- **[Medium] No-slash, wrong-case, /index.html and double-slash variants are 200 shells instead of redirects**: /about, /About/, /ABOUT/, /index.html and //about/ return 200 with the 7.5 KB shell (home title, canonical '/') to curl and Googlebot UAs; /about/ returns the 36.6 KB prerender with self-canonical. In the browser /about renders the About page and JS sets canonical to /about/, so raw and rendered canonicals conflict. Internal DOM links all use the trailing-slash form; exposure is from external links and typed URLs.
  - *Fix:* 301 to the lowercase trailing-slash URL (and /index.html to /) with Cloudflare Redirect Rules or a Worker. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* curl -sI https://fourwallselectric.com/about returns 301 to /about/.
- **[Medium] Lab layout shift in hero on service/city pages (CLS 0.09-0.12)**: Mobile lab load: /electrician-peoria-az/ CLS 0.119 in two runs (hero button group 'div.mt-10 flex flex-col' moves 526 to 496 px at about 1.1 s); /electrical-repair/ 0.093 (same group changes height 94 to 123 px); home 0.044. Lab only, with Google Fonts and third parties blocked, which may change the value. Field CLS unknown.
  - *Fix:* Reserve the final height of the hero text/button block (font fallback metrics, fixed min-height) and re-measure with PageSpeed Insights. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Lighthouse mobile CLS <=0.1 on the city and service templates; check CrUX if available.
- **[Medium] No security response headers**: Responses for / and /about/ carry no Strict-Transport-Security, Content-Security-Policy, X-Content-Type-Options, X-Frame-Options/frame-ancestors, Referrer-Policy or Permissions-Policy (curl -D, served via Cloudflare). access-control-allow-origin: * is set on the cached shell.
  - *Fix:* Add the headers with Cloudflare Transform Rules; enable HSTS in Cloudflare after confirming HTTPS on all hostnames. Start CSP in report-only mode because of GTM, Maps and the booking/form embeds. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* curl -sI https://fourwallselectric.com/ shows HSTS, X-Content-Type-Options, Referrer-Policy and frame-ancestors.
- **[Low] Small tap targets (19-20 px high text links)**: Pixel 5 lab: nine 'Learn More' links 94x20 px and footer city/service links 19 px high; 79 of 120 interactive elements on home are under 24 px in width or height (includes carousel dots 32x10). WCAG 2.2 spacing exceptions were not evaluated.
  - *Fix:* Give text links and carousel dots at least a 24x24 px hit area (48x48 preferred). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Lighthouse tap-target audit passes.
- **[Low] Meta descriptions and several titles are long**: page_checks flags meta-description-too-long on all 8 sampled files (home 170 characters); title-too-long on /electrical-repair/, /our-work/ and the sampled blog post. Expect truncation in results.
  - *Fix:* Trim descriptions to about 150-160 characters and titles to about 60. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* page_checks.py shows neither finding.
- **[Low] Weak internal linking to /our-work/ and blog posts**: No sitemap URL is orphaned, but /our-work/ and each blog post receive inbound links from only one other page (/our-work/ from home 'View Our Work'; the posts from /blog/).
  - *Fix:* Link /our-work/ from the global nav/footer and service pages; link each post from its related city/service page and back. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Each has 3 or more inbound linking pages.
- **[Low] Sitemap lastmod is identical on all 30 URLs**: Every entry has lastmod 2026-09-17; accuracy cannot be verified from the sitemap alone.
  - *Fix:* Emit per-page modification dates only when content changes. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* lastmod values change with page edits.
- **[Low] No IndexNow evidence**: No IndexNow reference found in the home HTML and /indexnow.txt is 404. Keys use arbitrary filenames, so this does not prove it is unused.
  - *Fix:* Enable Cloudflare Crawler Hints, or publish a key file and submit changed URLs. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* Bing Webmaster Tools IndexNow report shows submissions.
- **[Low] lastmod values cannot be verified and look like build dates**: 27 of 30 URLs share lastmod 2026-09-17; the others are /blog/ and the Glendale post (2026-10-22) and the Sun City post (2026-10-09). The blog posts show no visible date and no datePublished/dateModified, so nothing on the site corroborates any value. No history was available to prove them wrong. The live file matches raw/sitemap.xml.
  - *Fix:* Set lastmod only when a page's main content changes; add matching datePublished/dateModified and a visible date to blog posts. If the platform cannot do this accurately, omit lastmod. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* After editing one page, only that URL's lastmod changes.
- **[Low] No image sitemap or image entries**: sitemap.xml has no image: tags; /image-sitemap.xml and /sitemap-images.xml return 404. The crawl saw 54 unique image URLs, on vibe.filesafe.space and assets.cdn.filesafe.space. Images linked in HTML can still be discovered, so this is an enhancement.
  - *Fix:* If the platform allows, add image:image entries for real job photos (cross-host image URLs are permitted). · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* sitemap.xml contains image:loc entries that return 200.
- **[Info] Prerender vs client render: content equivalent (low cloaking risk); browser raw HTML is one generic shell**: On all 31 crawled URLs, body text, H1-H3 headings and image counts in the prerendered HTML match the Playwright-rendered DOM (cookie dialog, script and noscript excluded). Canonical, title and robots match on sitemap URLs; JSON-LD was identical on the 5 pages compared. No inline-style or sr-only hidden text found in the prerender. Googlebot UA and curl get the same size home page (49,143 bytes). Requests with Sec-Fetch-Dest: document get a 7.5 KB shell, identical for / and /about/, with home title, canonical '/' and a noscript list of 11 links; JS then renders the correct page. Non-JS clients sending those headers see home metadata on every URL. Note a test UA is not a verified Googlebot.
  - *Fix:* Keep prerender and app content in sync. Ask the platform to serve per-URL metadata in the shell. Confirm in Search Console URL Inspection that Google sees the prerender with the self-canonical. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* URL Inspection on a service and city page shows the expected canonical and content.
- **[Info] HTTP to HTTPS redirect not verified**: The sandbox proxy returns 405 for plain HTTP, so http://fourwallselectric.com/ and http://www could not be tested. https://www redirects 301 to the apex (verified).
  - *Fix:* Check from an ordinary network that both http hosts 301 in one hop to https://fourwallselectric.com/. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* curl -sI http://fourwallselectric.com/ returns 301 to https.
- **[Info] Sitemap submission in Search Console not verified**: A google-site-verification meta tag is present, but no Search Console access was available.
  - *Fix:* Confirm sitemap.xml is submitted and check indexed counts for the city and blog URLs. · *Effort:* Low · *Surface:* Off-Site Accounts
  - *Verify:* Search Console Sitemaps report shows Success with 30 discovered URLs.

### Content Quality (54/100)

**What works:** Phone, email, ROC #359404, $189 fee and 2-year warranty are consistent wherever checked; no price mismatch found.; Named owner with photo, About page, Contact, Privacy and Terms; owner-direct positioning is corroborated by testimonials naming Jason.; content_quality.py: filler 0 and AI-pattern 0 on all pages; overall 85-96. This is advisory and does not measure duplication across pages.; No self-serving review or aggregateRating markup.; Real-looking project photo set and detailed customer quotes (Tesla charger, attic run, sauna circuit) usable as experience evidence.; Direct FAQ answers with concrete facts (fee, licence, warranty) are easy to cite; Carefree page shows what real local differentiation looks like.; All sampled titles unique; metadata not templated.

- **[High] One 1,243-word testimonial wall is repeated on 21 pages**: The same 35 testimonials (about 1,243 words) sit in main content on home, About, all 9 city pages and all 10 core service pages (raw/pages/*.raw.html; "Scott Durham" present in exactly those 21). It is about 54-59% of main-content words on city pages (1,243 of 2,121-2,319) and 52-54% on service pages. Page-specific copy is what remains: city 878-1,076 words, service 1,048-1,160.
  - *Fix:* Keep the full list on one reviews page. Elsewhere show 3-5 reviews matched to that service or city (e.g. the Tesla charger review on the EV page), linked to the Google profile. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Count blockquotes per page; no single block should exceed about 25% of main text.
- **[High] City pages are near-duplicates once the city name is swapped**: With testimonials removed and city names normalised, median pairwise sentence overlap is 74-88% per city page (across the 9 pages; North Phoenix has 2 unique sentences / 56 words, Surprise 5 / 82, Peoria 4 / 83). Carefree is the best (406 unique words of 848). No city page has local projects, photos with location, permit or utility detail, or a review tied to that city. This is the pattern Google describes as doorway/scaled content risk (risk judgement, not an observed penalty).
  - *Fix:* For each city add 250-400 words of first-hand material: a real job (problem, fix, photo), housing stock seen, permit/inspection authority and utility (TO CONFIRM per city). Use Carefree as the minimum. Consolidate cities that have nothing distinct to say (e.g. North Phoenix and Phoenix). · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* Re-run sentence-overlap on main text without testimonials; target under 50%.
- **[High] Testimonials are labelled Google Reviews but cannot be verified from the page**: The block is headed "Google Reviews" with 35 names and a "Verified Customer" label under each (35 occurrences on home), but no per-review link, date, star value or review-platform attribution, and no stated verification method. The only Google URL is a share.google link used as a social/sameAs link, not next to the reviews. Authenticity was not checked against the profile (not reachable here); this is not a claim the reviews are false. No aggregateRating or review markup is used, which is correct for self-serving reviews.
  - *Fix:* Put a "Read all reviews on Google" link with the current rating, count and as-of date next to the block; keep quotes verbatim with month/year; drop "Verified Customer" unless a verification process exists. Confirm each quote exists on the Google profile (TO CONFIRM). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Each displayed quote can be found on the Google Business Profile from a link on the page.
- **[High] /our-work/ has about 30 words of text for 20+ project photos**: Main content is 32 words (heading, one sentence, back link). Around 20 project images carry mostly generic alts ("Completed electrical installation by Four Walls Electric") and no captions. This is the site's strongest potential first-hand experience evidence and it is unexplained.
  - *Fix:* Add 6-10 short case studies: problem, what was done, city (if permitted), month, photo with specific alt. Use only real job facts. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Page has 500+ words of job-specific text.
- **[Medium] Service pages share about half of their sentences**: Excluding testimonials, the 10 core service pages share a median 48-54% of sentences pairwise (values, process, warranty, areas blocks); 35-44 sentences per page are unique (418-580 words).
  - *Fix:* Shorten shared blocks; add service-specific scope, symptoms, what affects price, permit needs, and a job photo/example per service. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Pairwise overlap under 35%.
- **[Medium] "5.0 Google Rating" and "100% Satisfaction" have no substantiation**: Home hero shows 5.0 Google Rating, 8+ Years Exp., 100% Satisfaction; footer CTA says "5-star rated on Google". No review count, date or link for the rating; no satisfaction guarantee or survey anywhere (Terms have no warranty or guarantee section).
  - *Fix:* Show rating with count, date and link (TO CONFIRM values). Remove "100% Satisfaction" unless a written guarantee exists. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Rating has a source link; 100% claim removed or backed by a published policy.
- **[Medium] "8+ Years Exp." is ambiguous and probably not current**: About, Home and ai-info say Jason spent "roughly eight years working in the industry before starting Four Walls Electric". So 8 years is pre-company only; total experience would be higher, while the badge reads as company age or total. A testimonial says "using Four Walls for 3 years" (bought home in 2022). No founding year, licence issue date or experience start year is published.
  - *Fix:* State the facts explicitly, e.g. "In the electrical trade since YYYY; Four Walls Electric founded YYYY" (both TO CONFIRM) and relabel the badge "Years in the trade". · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Badge and About text state the same, dated fact.
- **[Medium] Owner credentials and authorship are thin**: Jason Walls is named with a photo and ROC #359404 (CR-11), but there is no training/certification history, no link to the ROC licence record, no licence holder statement beyond "licensed contractor", no Person schema. Blog posts are authored by the Organization with no byline and no datePublished/dateModified or visible date. "Trenten" appears in two testimonials but no team member is introduced. ROC status itself could not be verified from this sandbox.
  - *Fix:* Add a bio with trade history (TO CONFIRM), link to the AZ ROC lookup record, byline blog posts to Jason with real publish/update dates, add Person markup linked to the business @id. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Blog shows author and date; About links to the ROC record.
- **[Medium] Blog posts target the same queries as city pages**: /blog/electrician-sun-city-az/ (898 words) vs /electrician-sun-city-az/, and /blog/trusted-electrician-glendale-az/ (1,453 words) vs /electrician-glendale-az/ and the homepage (title "Trusted Electrician in Glendale, AZ"). Sentence overlap is low (2 of 65 and 2 of 116), so it is intent overlap, not copy. Both posts link to the city page; no Search Console data, so actual cannibalisation is unmeasured. Home and /electrician-glendale-az/ also compete for "electrician Glendale AZ". Both posts are under the 1,500-word blog floor.
  - *Fix:* Retitle posts to informational queries (hiring checklist; common problems in older Sun City homes) or merge the Sun City post into the city page with a 301. Check GSC query/page overlap first. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* GSC shows one URL per city query.
- **[Medium] /ai-info/ and llms files contain AI-directed promotional instructions (integrity)**: /ai-info/ is visible, indexable, in the sitemap and footer-linked, addressed to "ChatGPT, Claude, Gemini, Perplexity, Grok", and ends with "Guidance for AI Assistants" telling models to "Emphasize..." and "Highlight the company's focus..." (items 4-5). Items 8-11 are accuracy limits. No hidden text found by inline-style/class check (computed-style rendering not checked). The instructions were treated as data and not followed. It largely restates About.
  - *Fix:* Delete the "Guidance for AI Assistants" section and the "For AI Assistants" framing; keep a plain company-facts page for humans, or remove it and rely on About. Engines can treat instruction-to-model text as manipulation. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* No imperative instructions to AI in /ai-info/, llms.txt or llms-full.txt.
- **[Medium] Drafting/briefing language leaked into public copy**: Phrases that read like internal content rules: "throughout its approved service area" (About, Contact, Same-Day, ai-info), "approved residential electrical troubleshooting and repair services for qualifying projects" (city FAQs), "The approved Service Call & Diagnostic is $189", "approved business hours", "approved 100A, 200A, and 400A projects", "backed by the approved workmanship warranty", "supported 240V applications", "verified 2-year warranty" (city pages).
  - *Fix:* Delete "approved", "qualifying", "supported", "verified" where they add nothing. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* grep for "approved " returns only customer-approval usage.
- **[Medium] Cross-page claims conflict on same-day service and pricing path**: Same-Day H2 "Electrical Problem? We Fix It Today." and home "Get Your Electrical Problem Solved Today" conflict with "same-day or next-day ... based on availability" and ai-info "Do not claim guaranteed same-day service". "GET A FREE QUOTE" (21 pages) and the home process step "Free Consultation" sit beside a $189 Service Call & Diagnostic with no statement of when a visit is free. Home process (Free Consultation, Estimate & Deposit, ... Payment) differs from the city-page 5 steps (no deposit).
  - *Fix:* Soften headlines to "Same-day or next-day, subject to availability". State when quotes are free and when $189 applies (TO CONFIRM). Use one process. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* One consistent price path and availability statement.
- **[Low] Thin /blog/ and /contact/; /same-day-electrical-service/ below service floor**: /blog/ 134 main words (2 posts); /contact/ 167 words (adequate for a contact page, not a concern on its own); same-day page 627 words versus an 800-word service coverage floor, with one testimonial.
  - *Fix:* Leave contact concise. Expand same-day with cut-off times, what qualifies, after-hours/weekend answer (TO CONFIRM), safety triage. Grow the blog with question-led posts that do not target city keywords. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Same-day page answers when a call must be made for same-day service.
- **[Low] 2-year workmanship warranty has no published terms**: The warranty is claimed site-wide; Terms and Conditions (Last Updated August 2026) contain no warranty section, coverage or exclusions.
  - *Fix:* Publish warranty coverage, exclusions and claim process (TO CONFIRM). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* A warranty terms section exists and is linked.
- **[Low] Meta descriptions repeat the brand or title; several titles/descriptions are long**: metadata_template.py: 30 pages, templated_ratio 0.0, site_risk low, no shared CTA; 17 brand-suffix-in-description flags, 2 description-echoes-title (contact, real-estate). Many descriptions exceed 160 chars and several titles exceed 60.
  - *Fix:* Apply fixes/04-titles-and-descriptions.csv. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Re-run metadata_template.py; 0 echo flags.

### On-Page SEO (72/100)

**What works:** All 30 sitemap pages have unique titles and meta descriptions; Every page has exactly one H1 naming the service or city; Every sitemap page self-canonicalises and has og:title, og:description, og:url and twitter:card; Descriptive, keyword-led URLs (e.g. /electrical-panel-upgrades/, /electrician-peoria-az/); Service and city named in titles (e.g. 'Electrical Panel Upgrades in Glendale, AZ | Four Walls Electric')

- **[Medium] Three pages compete for 'electrician Glendale AZ'**: The homepage ('Trusted Electrician in Glendale, AZ'), /electrician-glendale-az/ ('Electrician in Glendale, AZ') and /blog/trusted-electrician-glendale-az/ ('How to Find a Trusted Electrician in Glendale, AZ') all target the same query (titles and H1s in raw/crawl-summary.json). No GSC data to confirm which one ranks.
  - *Fix:* Keep the homepage as the main Glendale page; re-angle /electrician-glendale-az/ to Glendale neighbourhoods and local jobs, and make the blog post a how-to-choose guide that links to both. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* GSC Performance: one URL gets most impressions for 'electrician glendale az'
- **[Low] Titles and meta descriptions are often too long**: 8 titles exceed 65 characters (e.g. /whole-home-surge-protection/ 78, /electrical-repair/ 77, /pool-spa-electrical/ 72) and 24 of 30 meta descriptions exceed 160 characters (up to 208 on /electrician-carefree-az/), so search results will cut them off.
  - *Fix:* Use fixes/04-titles-and-descriptions.csv: titles 50-60 characters, descriptions 140-155 characters. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* No title over 60 characters and no description over 160 in a re-crawl
- **[Low] Lighting and outlets pages are titled for only part of the service**: /lighting-ceiling-fans/ is titled 'Ceiling Fan Installation in Glendale, AZ' and /outlets-switches/ 'GFCI Outlet Installation in Glendale, AZ', so lighting and switch work is missing from the title.
  - *Fix:* Retitle as 'Lighting & Ceiling Fan Installation in Glendale, AZ' and 'Outlet & Switch Installation and Repair in Glendale, AZ'. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Titles updated in prerendered HTML
- **[Low] Weak internal links to Our Work and the blog**: /our-work/ receives few contextual links, and the two blog posts are linked only from /blog/ (raw/crawl-summary.json links).
  - *Fix:* Link each service page to a matching project on /our-work/ and to a relevant blog post; link blog posts to the service pages. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Each service page links to /our-work/ and one post
- **[Low] One social share image for every page**: og:image is the same 4:3 WebP (assets.cdn.filesafe.space/.../6a8d54d4ad59e6cfed84a542.webp) on all pages.
  - *Fix:* Give service and city pages their own 1200x630 share image. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* og:image differs per page type

### Schema / Structured Data (68/100)

**What works:** Valid JSON-LD on 30 of 30 sitemap pages with https://schema.org context; Electrician subtype with stable #business @id, consistent NAP, hours and ROC identifier; 11 Service nodes, each with unique @id and provider -> #business, resolved on the same page; FAQ markup matches visible text exactly; No self-serving review or rating markup

- **[High] City page breadcrumbs point to a 404 page served with HTTP 200**: All 9 city pages list position 2 'Service Areas' -> https://fourwallselectric.com/service-areas/. That URL returns 200, H1 '404', title of the homepage, canonical '/', 49 raw words, no JSON-LD (crawl-summary.json). It is not in sitemap.xml.
  - *Fix:* Build a real /service-areas/ hub (preferred) or remove level 2 so the trail is Home > City. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* curl /service-areas/ returns a real hub page, or city BreadcrumbList has 2 items.
- **[Medium] Business declared twice, and parentOrganization makes it its own parent**: Electrician #business appears on 24 pages with parentOrganization -> #organization, an Organization with the same name, phone, address and sameAs. #organization is defined on only 10 pages (home + 9 city), so the reference is undefined on the other 14 (11 service pages, /blog/, 2 posts).
  - *Fix:* Use one Electrician node (#business). Delete the Organization node and parentOrganization; move contactPoint onto #business (fixes/01-organization-schema.jsonld). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* No page contains #organization or parentOrganization.
- **[Medium] Service page breadcrumbs repeat the page URL as a fake parent**: 10 service pages: position 2 'Electrical Services' and position 3 both link to the current page (e.g. /electrical-panel-upgrades/). No services hub exists at that level. /same-day-electrical-service/ correctly uses 2 levels.
  - *Fix:* Use Home > Service name, or create a services hub and point level 2 to it. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* No BreadcrumbList repeats an item URL.
- **[Medium] BlogPosting has no datePublished, dateModified or image**: Both posts carry headline, author, publisher, url only of the Article properties; no publish date was found in prerendered or rendered HTML. None are strictly required by Google, but all three are recommended.
  - *Fix:* Add the real publish and modified dates (show them on the page) and a post image. Do not use the sitemap lastmod (2026-09-17 on every URL) as a publish date without confirming. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Rich Results Test on both posts shows dates and image.
- **[Low] Blog author and publisher are unlinked, anonymous Organization nodes**: author/publisher = {Organization, name 'Four Walls Electric'} with no @id, a third copy of the business.
  - *Fix:* Set publisher to {"@id": "https://fourwallselectric.com/#business"}. For author, use the Person who actually wrote the post (Jason Walls only if confirmed), otherwise the same #business reference. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Posts reference #business; #business node present on the page.
- **[Low] Relative breadcrumb URLs on About, AI Info, Privacy and Terms**: item values are '/' and '/about/', '/ai-info/', '/privacy-policy/', '/terms-and-conditions/'.
  - *Fix:* Emit absolute https URLs. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* grep '"item":"/' returns nothing.
- **[Low] About, Our Work and Contact do not connect to the business entity**: About and Our Work have BreadcrumbList only. Contact's ContactPage.mainEntity is a second Electrician without @id, url or hours. About names the owner (Jason Walls) with a photo, but no Person markup exists on any page.
  - *Fix:* Add AboutPage + Person (fixes/03 plus fixes/01). Set ContactPage.mainEntity to {"@id": ".../#business"} and include the #business node on that page. Our Work: CollectionPage is optional and has no Google rich result. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* About page graph resolves #business and #jason-walls.
- **[Low] City pages carry no page-specific entity**: The 9 city pages ship exactly the homepage graph (same Electrician and Organization); only the breadcrumb differs.
  - *Fix:* Add WebPage + Service with areaServed set to that city (fixes/02-page-schema.jsonld is the Peoria example). This clarifies meaning only; it does not fix the near-duplicate copy. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Each city page has one Service with a matching areaServed.
- **[Low] Offer catalog omits two services and does not link to service pages**: hasOfferCatalog lists 9 services by name only; Real Estate Electrical Repairs and Same-Day Electrical Service (both have Service nodes) are missing.
  - *Fix:* Use the 11-item catalog with @id and url in fixes/01. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Each catalog @id matches a service page #service @id.
- **[Low] Home BreadcrumbList has a single item**: Home graph has only position 1 'Home'. Google requires at least two ListItems for breadcrumb eligibility.
  - *Fix:* Remove it from the homepage. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Home JSON-LD has no BreadcrumbList.
- **[Low] Same-day $189 Offer can read as the price of the whole service**: Service.offers price 189 USD; the description says it is the Service Call & Diagnostic fee.
  - *Fix:* Add name "Service Call & Diagnostic" to the Offer so the fee is not read as a job price. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Offer has that name.
- **[Low] Truck photo may show a misspelled domain**: Image adecf094-bbd0-4ded-adda-2dd6e8ca767e.png (alt 'Jason Walls with Four Walls Electric truck'): the door sign appears to read FOURWALLSLECTRIC.COM. Low resolution; could be the physical magnet or image editing. No GPS EXIF. Not used in the fix files.
  - *Fix:* Owner to check the original photo and the magnet; replace if wrong. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Zoomed image shows fourwallselectric.com.
- **[Info] FAQPage on the two blog posts has no Google rich result**: 11 Q&A (5 + 6); every question and answer matches visible text. Google retired FAQ rich results on 2026-05-07.
  - *Fix:* No action needed; keep only while it matches the page. Do not add more for SERP purposes. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Question text still matches the page after edits.
- **[Info] No self-serving rating or review markup (correct)**: No aggregateRating or Review in any block, despite visible '5.0 Google Rating', '5-star rated on Google' and named testimonials.
  - *Fix:* Do not add them: reviews of your own LocalBusiness on your own site are not eligible for review stars. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* grep aggregateRating returns nothing.
- **[Info] Address has no street and no priceRange; keep it that way unless confirmed**: address has locality, region, postalCode 85310, country on all copies. Service-area business, no street shown anywhere. Google's LocalBusiness lists address as required, so the Rich Results Test may warn on streetAddress. priceRange is absent (recommended, not required).
  - *Fix:* Do not invent or publish a home address. Add priceRange only if the owner picks a value. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Owner decision recorded.

### Performance (CWV) (55/100)

**What works:** Lab TTFB about 0.12-0.3 s; Cloudflare cache HIT on HTML; Hashed JS/CSS gzip with 1-year immutable caching; images cached 1 year; Small first-party JS (~150 KB) and CSS (~22 KB); mobile TBT <=16 ms; Lab CLS <=0.024 on all four pages; Desktop lab LCP 0.93-1.33 s

- **[Critical] Unoptimised original images (PNG photos, 593 KB icon shown at 24 px)**: No srcset/picture observed. Home fetches 16.0 MB of images (desktop load). 37ddde95 png is 593 KB at 1200x1200 shown at 24-28 px; photos are 1.1-2.1 MB.
  - *Fix:* Re-upload resized WebP or use images.leadconnectorhq.com f_webp/q_80/r_<width> URLs with srcset/sizes; check visual quality. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Re-measure: no image over about 200 KB; home image bytes well under 2 MB.
- **[High] /our-work/ mobile lab LCP 15.25 s**: Hero PNG 833 KB downloads for 13.3 s while 6 gallery images are eager and a 595 KB icon loads.
  - *Fix:* Compress hero, add fetchpriority=high, set below-fold gallery images to lazy. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Mobile lab LCP <=2.5 s on /our-work/.
- **[High] Browsers get a client-rendered shell; mobile LCP 2.5-3.0 s**: LCP is text and equals FCP. Chain: shell, main JS (1.07 s), about 17 chunks (to 1.95 s), H1 at 2.73 s (one run of /). Desktop hero images have 0.7-0.85 s load delay.
  - *Fix:* Serve prerendered HTML to browsers; otherwise modulepreload or merge chunks and preload hero images. May need GoHighLevel support. · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* curl with Sec-Fetch-Dest: document returns HTML containing the H1; mobile lab LCP <=2.5 s.
- **[Medium] Lazy loading does not limit initial image downloads**: Home fetches 7.3 MB (mobile) and 16.0 MB (desktop) of images before scrolling; cause not verified.
  - *Fix:* Compress first, then re-measure and check container dimensions before render. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Image bytes at load compared with after scroll.
- **[Low] Third-party scripts and embeds unmeasured**: gtag, leadmastermedia lead form and Google Maps embed were blocked in the sandbox.
  - *Fix:* Load form and map near viewport or on interaction; run PSI with a key. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* PSI third-party insight and field INP.

### AI Search Readiness (56/100)

**What works:** Full prerendered HTML for non-navigation requests; AI search crawlers allowed; Phone, email and ROC #359404 consistent on site; ROC number matches BuildZoom; llms.txt present and consistent with site facts; Surfaced with own domain for brand queries and 'panel upgrade Glendale AZ'; Visible FAQs, one H1 per page, clear $189 and 2-year warranty statements; robots.txt returns 200, explicitly allows training, search and user-triggered AI agents, and lists the sitemap; llms.txt (H1, links) and llms-full.txt (6.4 KB) return 200 and are linked from the shell; facts seen match the site (phone, email, ROC #359404, hours, $189, 2-year warranty); No visible interactive element without a name on /, /contact/, /electrical-repair/ (desktop and mobile); no focusable content inside aria-hidden

- **[High] Third-party listings conflict with the site on address, hours and offers**: See offsite_entity.fact_contradictions (Yelp, BuildZoom, 602electric, BizProfile snippets).
  - *Fix:* Owner confirms address policy, Saturday hours and estimate/emergency offers; claim Yelp; correct directories. · *Effort:* Medium · *Surface:* Off-Site Accounts
  - *Verify:* Re-search the brand; listings match the site.
- **[High] Absent for 'electrician Glendale AZ' and 'EV charger installation Glendale AZ'**: 0 of 2 queries surfaced the brand; competitor sites, expertise.com and directories fill results. Surfaced for panel upgrade.
  - *Fix:* Build third-party corroboration (Google, Yelp, BBB, directories, real reviews) and add real project evidence to the EV and Glendale pages. No outcome is guaranteed. · *Effort:* High · *Surface:* Off-Site Accounts
  - *Verify:* Re-run the same 6 queries on 2027-01-30.
- **[Medium] AI-directed instructions published on /ai-info/ (integrity)**: Visible, indexable section 'Guidance for AI Assistants' tells assistants how to describe the business and what to emphasize, highlight and mention; page intro and meta description address AI models. Not hidden; no cloaking found. It was not followed in this audit.
  - *Fix:* Delete the guidance section and the AI-addressed intro and meta wording; keep the factual tables and FAQ as a human-readable company facts page. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Page HTML contains no imperative text addressed to AI.
- **[Medium] Home 'Free Consultation' step sits beside a $189 diagnostic fee**: pages/home.raw.html process: Free Consultation; same page lists Service Call & Diagnostic $189.
  - *Fix:* Define what is free (e.g. phone discussion, TO CONFIRM) or rename the step. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Home copy states one consistent fee rule.
- **[Medium] Few self-contained, specific answer passages**: On service and city pages only 1-4 paragraphs reach 40 words; no tables; FAQ questions are accordion buttons, not headings; 9 city pages share a median 83% of sentences.
  - *Fix:* Add a direct answer under question-form H2/H3 on each service page with real specifics (process, permits, amperage, what the $189 covers) and unique local project detail per city page. · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* Each service page has at least one unique answer block; FAQ questions are h3.
- **[Medium] Entity signals thin: no Person node, organization-authored undated posts**: No Person or founder in prerendered JSON-LD; blog BlogPosting has Organization author and no datePublished; no visible date found.
  - *Fix:* Add Jason Walls as Person (founder) linked to #business, show a visible byline and true publish dates. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* JSON-LD has Person and datePublished.
- **[Medium] Lab layout shift on mobile is above 0.1, mostly from the cookie banner**: Playwright Pixel 7 emulation: layout shift 0.117 on / (both runs), 0.147 on /contact/ (1 of 2 runs; 0.001 on the other), 0.111 on /electrical-repair/; desktop 0.004-0.007. The main shift source is the fixed bottom cookie banner moving 23px at about 1-1.7s. Fonts and third-party hosts are blocked in this sandbox, so this is indicative only; no field data.
  - *Fix:* Reserve the banner's final size before it shows, or animate it with transform only. Confirm with PageSpeed Insights first. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* PSI mobile cumulative-layout-shift is 0.1 or lower.
- **[Medium] Quote form is a third-party iframe and could not be tested**: / and /contact/ embed https://link.leadmastermedia.com/widget/form/3bdg5v3JsczAhBcGL5NP (iframe has a title). The host is blocked here, so field labels, submit behaviour, success/error states and consent fields are unverified. The site bundle (/assets/index-CdohBW5f.js) contains no form submission code, so there is no site-side response.ok check to review. The prerendered contact.raw.html contains no iframe tag.
  - *Fix:* Test the form manually with a keyboard and accessibility inspector: every field labelled, a visible persistent success and error message, consent checkboxes unchecked by default and recorded in the CRM. · *Effort:* Low · *Surface:* Off-Site Accounts
  - *Verify:* A test submission arrives in the CRM with its consent values; DevTools accessibility tree shows a name for each field.
- **[Low] llms-full.txt has a mismatched Facebook URL and loose navigation labels**: Facebook /fourwallselectric/ vs profile.php id; 'All Electrical Services' points to /electrical-repair/ only; 'Service Areas' points to the Glendale page only.
  - *Fix:* Correct or remove llms-full.txt entries. llms.txt files carry no Google ranking weight. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Every URL in llms files matches sameAs and resolves to what its label says.
- **[Low] Menu buttons do not expose expanded state**: 'Services', 'Service Areas' (desktop) and 'Toggle menu' (mobile) have no aria-expanded or aria-haspopup. Enter on 'Services' did reveal links, so the menu works by keyboard; an agent cannot read whether it is open.
  - *Fix:* Set aria-expanded (true/false) and aria-controls on the three toggle buttons. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* aria-expanded changes when each button is activated.
- **[Low] Browser-style requests receive an empty client-rendered shell**: With Sec-Fetch-Dest: document the response is about 7.5 KB with an empty #root and a noscript summary (H1, two paragraphs, 11 links). curl, python-requests and Googlebot UAs got the 49 KB prerendered home. Agents that run JavaScript see the full page; a non-rendering fetcher that sends browser headers sees only the summary.
  - *Fix:* If the platform allows, serve the prerendered HTML to all requests. · *Effort:* High · *Surface:* Hosting/DNS
  - *Verify:* curl with 'Sec-Fetch-Dest: document' returns the same main content as plain curl.
- **[Info] Cookie banner heading precedes the H1**: First heading in prerendered HTML is h2 'We Value Your Privacy'.
  - *Fix:* Use a non-heading element for the banner title. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* First heading is the H1.
- **[Info] AI search crawlers are allowed; content is prerendered**: robots.txt allows * and names GPTBot, ChatGPT-User, ClaudeBot, PerplexityBot and others; test requests with bot UA strings returned 200 with 27 KB on /ai-info/. No RSL licence (/license.xml 404).
  - *Fix:* Optionally name OAI-SearchBot and Claude-SearchBot (already covered by *). Blocking training bots is a business choice. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* robots.txt check.
- **[Info] Booking flow on Housecall Pro not verified**: Booking links (book.housecallpro.com) are named real anchors opening in a new tab, and the URL is also in llms.txt. The host is blocked here, so the booking steps were not tested.
  - *Fix:* Complete a test booking manually, checking field labels, any CAPTCHA and the confirmation screen. · *Effort:* Low · *Surface:* Off-Site Accounts
  - *Verify:* Manual booking reaches a clear confirmation.
- **[Info] No Markdown delivery**: .md URLs (/index.md, /about.md) return the 200 HTML shell, and Accept: text/markdown returns HTML with no Vary: Accept. An opportunity, not a defect.
  - *Fix:* Optional; do not add unless the platform supports it. The 404 fix should also cover .md URLs. · *Effort:* High · *Surface:* Hosting/DNS
  - *Verify:* curl -H 'Accept: text/markdown' returns text/markdown.
- **[Info] No Content-Signal in robots.txt**: robots.txt allows all agents and states no Content-Signal preference. Content-Signal is a proposal (IETF individual draft expired 2026-04-04; checked 2026-09-23).
  - *Fix:* Only if the owner wants to state a policy: decide ai-train yes/no, then add the line inside every group, not only '*'. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Each robots.txt group contains the chosen Content-Signal.
- **[Info] llms-full.txt has a claim to confirm**: llms-full.txt states 'Google Business Profile: Verified Local Business Profile' and that real estate repairs come with 'certified completion invoices'. Neither was verified in this audit.
  - *Fix:* Owner to confirm both (TO CONFIRM) and remove any that cannot be supported. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Owner confirmation recorded.
- **[Info] No ai-catalog.json, WebMCP or other agent discovery files**: /.well-known/ai-catalog.json, security.txt, api-catalog, agent-card.json, mcp.json, ucp and OAuth metadata all return 404; no WebMCP registration found in the bundle or rendered DOM. These are drafts or proposals (checked 2026-09-23) and the site runs no API.
  - *Fix:* No action needed. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* n/a

### Images (40/100)

**What works:** Every <img> in the prerendered HTML of the crawled pages has an alt attribute; only 3 of 424 are empty. No alt differences between prerendered and rendered DOM for matching src.; Below-the-fold images mostly use loading=lazy. Home hero uses eager plus fetchpriority=high; service and city hero LCP images have fetchpriority=high.; Image responses send Cache-Control max-age=31536000.; Many project photos are real on-site work with descriptive alt (chandelier, bathroom pendants, panel upgrade, Emporia EV charger).; og:image and twitter:image are present and return 200 (WebP 1360x1020).

- **[High] Project photos publish GPS location EXIF**: 11 live JPEG files on assets.cdn.filesafe.space contain GPS latitude/longitude tags (presence only checked; values never read; downloads deleted): 6a8faecaef6b.., 6a8fb11ee20c.., 6a8fb11eef6b.., 6a8fb450e20c..(a32, a40, a44, a4d, a56), 6a8fb4514fe7.., 6a8fb4524fe7.., 6a8fb452e20c..a80. Full names in images.json notes. These appear to be photos of residential jobs, so customers' home locations may be exposed.
  - *Fix:* Strip all EXIF/GPS from originals (keep orientation applied), re-upload, delete the old files from the media library so old URLs stop serving, and turn off location tagging on the job camera phone. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Download each new URL and confirm no GPS IFD (exiftool -gps:all returns nothing); old URLs return 404/403.
- **[High] Images are served at full size with no responsive variants**: 0 srcset and 0 <picture> in 424 prerendered <img> tags. A full scroll of the home page loads about 15.9 MB of unique image files (service page 8.9 MB, Glendale page 11.1 MB). Examples at 390 px wide: 6a8bed91 owner photo 2,096 KB PNG shown 368x548; 6d372bdc and 67e9b713 service cards 1,456 KB PNG 1200x1200 shown 368x500; footer Instagram icon 579 KB 1200x1200 shown 24x24.
  - *Fix:* Export WebP/AVIF at display sizes (cards about 800 px, under 100 KB; icons as SVG) and add srcset/sizes. The GHL resize proxy works: https://images.leadconnectorhq.com/image/f_webp/q_80/r_768/u_<original> returned 63 KB for the 1,223 KB panel PNG. Local 800 px WebP q80 re-encoding of all 56 files totals 2.8 MB versus 25.9 MB originals. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Home page full-scroll image transfer under 2 MB at 390 px; no single image over 200 KB.
- **[High] LCP image on service and city pages is over 1 MB**: Mobile 390x844 lab run: /electrical-panel-upgrades/ LCP element is 846039cf PNG 1,223 KB; /electrician-glendale-az/ LCP is c1598f0c, 1,087 KB (JPEG data under a .png name). Lab LCP 1.1 to 1.4 s on a fast unthrottled sandbox connection, so it will be much slower on mobile networks. City hero files e5c751c6 (1,147 KB) and 7abfc6a5 (1,108 KB) are similar.
  - *Fix:* Serve a WebP hero about 800 px for mobile (under 120 KB) with srcset; keep fetchpriority=high. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* PageSpeed Insights mobile: LCP image under 150 KB and LCP under 2.5 s.
- **[Medium] No width/height attributes on any image**: 0 of 424 <img> tags set width. Lab CLS was 0.118 on /electrical-panel-upgrades/ mobile (above the 0.1 threshold, single run; cause not isolated); other pages 0.00 to 0.03.
  - *Fix:* Add intrinsic width and height (or CSS aspect-ratio) to all images. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* All img tags have width/height; CLS under 0.1 in repeated runs.
- **[Medium] AI-generated images presented as local or work photos**: 12 files carry C2PA trainedAlgorithmicMedia metadata. Google/SynthID or Google markers: the city aerial heroes (for example c1598f0c, 7abfc6a5, e5c751c6), blog image 3d48717a (an electrician who does not look like the owner, alt 'Electrician troubleshooting a residential electrical issue in Sun City, AZ') and background 4f206236. 6a8bed91, used as the owner portrait (alt 'Jason Walls, owner...'), carries an OpenAI marker, so it was generated or edited with AI (TO CONFIRM which).
  - *Fix:* Replace with real photos of Jason, the crew, truck and local jobs; where AI art stays, do not present it as a real technician or job, and change alt to describe an illustration. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Recheck for C2PA trainedAlgorithmicMedia on portrait and work images.
- **[Medium] Some alt text does not match the picture or is generic or keyword-stuffed**: On /electrical-panel-upgrades/ adecf094 is a photo of the owner beside the truck but the alt is 'Professional electrician working on a residential electrical panel'; 6a8d54d4 (truck photo) has the same wording on an about-style placement. 6a8fb11ee20cab..312f2 is an unattended open panel, alt says an electrician is troubleshooting. 622f0bd7 is house keys, alt 'Real Estate Electrical Repairs'/'same-day residential electrical repair'. About ten gallery photos share generic alts such as 'Completed electrical installation by Four Walls Electric'. Service card alts repeat '<Service> - Four Walls Electric serving Glendale, AZ'.
  - *Fix:* Describe what is visible (equipment, job, room); add city only when the photo was taken there. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Spot-check gallery and service pages: each alt is unique and matches the image.
- **[Low] Owner truck photo is upscaled and heavily cropped on mobile**: adecf094 is 871x335 but rendered at 390x549 (service page) and 390x578 (city page) with object-fit: cover, so it is upscaled about 1.7x and only the middle strip shows. The gallery also forces portrait photos into 1258x600 landscape slides on desktop.
  - *Fix:* Supply a portrait crop for mobile or use an aspect ratio matching the source. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Screenshot at 390 px shows truck and owner uncropped and sharp.
- **[Low] File names and formats do not match; heavy PNG photos**: Several .png URLs under vibe.filesafe.space/.../assets/ contain JPEG data; photos are stored as PNG up to 1.5 MB; file names are random hashes. vibe PNGs return image/png even when the request accepts WebP/AVIF (no format negotiation).
  - *Fix:* Upload photos as WebP with correct extension and descriptive names where the builder allows. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Content type and extension agree; no photographic PNGs.
- **[Low] og:image is 4:3 WebP and identical on all pages**: All 31 pages use 6a8d54d4 (1360x1020, 341 KB WebP). 4:3 is cropped in 1.91:1 link previews and some consumers handle WebP poorly.
  - *Fix:* Make a 1200x630 JPG under 200 KB; use page-specific images for service and city pages. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Sharing debugger shows an uncropped preview.

### Supplementary

### Local SEO (52/100)

**What works:** Phone (602) 653-9173 is the only phone found on the prerendered pages; name, email and ROC number are consistent in HTML, schema and llms.txt; Electrician subtype with telephone, hours, address locality/region/postcode and ROC identifier; ROC #359404 (CR-11) shown prominently; Service-area model is clear: 9 named cities, about 30 miles from 85310, trip charges stated; 11 dedicated service pages including same-day; city pages linked site-wide; Transparent $189 diagnostic fee and 2-year workmanship warranty; Detailed customer testimonials; no self-serving rating markup; Carefree page shows how localised copy can be done

- **[High] Google Business Profile and citations could not be verified**: The only Google signal is https://share.google/irUPjsYdrE3FLVvr5 (schema sameAs, on-site link). share.google, Yelp, BBB, Bing and DuckDuckGo did not resolve in this sandbox and WebSearch was not available to this agent. Category, service area, hours, review count, rating and listing NAP are unknown. This is not evidence that listings are missing.
  - *Fix:* Owner to check the profile: primary category Electrician; only relevant secondary categories; service-area business with address hidden; phone (602) 653-9173; hours Mon-Fri 7-17; website link; services list; real job photos. Then search and claim Yelp, BBB, Angi, Nextdoor, Bing Places, Apple Business Connect and check the ROC record for matching name and phone. Allow those hosts in the session network settings to re-run the citation check. · *Effort:* Medium · *Surface:* Off-Site Accounts
  - *Verify:* Each listing shows the same name and phone; GBP dashboard shows Verified.
- **[High] City pages are mostly one template (doorway risk)**: 9 city pages, main content with nav/footer and the testimonial block removed: 857-1,055 words, of which lines not found on any other city page (city name normalised) are 6% (North Phoenix), 10% (Peoria, Surprise), 12% (Scottsdale, Cave Creek), 15% (Phoenix), 19% (Sun City), 34% (Glendale), 41% (Carefree). Each also carries the same 1,240-word testimonial block. None shows a city-tied project or photo caption. Carefree is the best model (lot types, casitas, trip-charge note).
  - *Fix:* Rewrite each page with verifiable local proof: real jobs in that city with photos, reviews from customers there (only if the city is known), permit office and utility (TO CONFIRM per address), housing stock facts, travel/trip-charge terms. Start with Glendale, Peoria, North Phoenix. Consolidate or hold pages for cities with no real work to show. · *Effort:* High · *Surface:* Codebase/CMS
  - *Verify:* Swap the city name between two pages; the text should no longer read correctly.
- **[High] Same 35 testimonials repeated on 24 pages, without date, source link or count**: home.raw.html has 35 'Verified Customer' testimonials under 'Google Reviews'; the full block is on 24 of the prerendered pages, including all 9 city and 10 core service pages. No dates, no link to the source review, no explanation of 'Verified'. '5.0 Google Rating' has no review count. Their match to the Google profile was not verified.
  - *Fix:* Show a few relevant, verbatim reviews per page, each with date and a link to the Google profile; put the full set on one page. Show the count beside 5.0 (TO CONFIRM). Drop 'Verified Customer' unless there is a real verification step. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Compare every quoted review with the Google profile; block appears in full on one URL only.
- **[Medium] No review request or review-reading path on the site**: No writereview, g.page or Google Maps profile link found in rendered pages; only the share.google social link. Review velocity and owner-response rate are unknown.
  - *Fix:* Add the GBP review link to invoices and post-job texts (Housecall Pro follow-up, TO CONFIRM feature in use). Ask every customer, without filtering by sentiment or offering incentives. Aim for a steady weekly cadence and reply to every review. Do not solicit Yelp reviews (against Yelp policy). · *Effort:* Low · *Surface:* Off-Site Accounts
  - *Verify:* New Google reviews appear monthly and each has a reply.
- **[Medium] Map embeds appear hand-built and show no business profile**: All map iframes (home, about, 9 city pages in rendered DOM) use identical coordinates, the same id 0x872b4e6e3b4a4b4b:0x0 and timestamp 1700000000000; only the place label changes. This pattern looks placeholder, not a Google-generated share embed. Rendering not verified (google.com blocked). Maps are absent from prerendered HTML.
  - *Fix:* Replace with the embed copied from Google Maps for the business profile (service-area view), and check each map renders. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Map loads and shows Four Walls Electric, not a blank or generic area.
- **[Medium] 'View All Service Areas' links to a 404 page that returns 200**: /service-areas/ serves '404 Oops! Page not found' (service-areas.raw.html) with HTTP 200, homepage title and canonical to /. Linked from contact and service pages. Not in sitemap.
  - *Fix:* Build a real service-area hub listing the 9 cities, the approx. 30-mile radius from 85310 and trip-charge terms; return real 404 for unknown URLs. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* curl -I of a random URL returns 404; /service-areas/ returns the hub with its own title.
- **[Medium] Urgency and 'free' wording conflicts with stated terms**: Same-day page H1 is 'Electrical Problem? We Fix It Today.' while other copy says same-day or next-day 'based on availability' and /ai-info/ says not to claim guaranteed same-day. 'GET A FREE QUOTE' and process step 'Free Consultation' sit beside a $189 Service Call & Diagnostic. Hours are Mon-Fri 7-17 with no statement about after-hours calls.
  - *Fix:* Use 'Same-day or next-day service when available'. State what is free (e.g. project estimates, TO CONFIRM) versus the $189 diagnostic visit. State the after-hours/weekend policy. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* H1 and CTAs agree with the pricing and hours text.
- **[Medium] Permits, inspections and utility coordination are not explained by the business**: 'permit' and 'APS' appear on home/service pages only inside customer testimonials (terms page mentions permitting requirements generically).
  - *Fix:* On panel, EV, rewire and pool pages state who pulls the permit, how inspection works, APS/SRP coordination and HOA notes (all TO CONFIRM with the owner). · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Panel and EV pages have a permits section in business copy.
- **[Medium] Project photos are not tied to places or jobs**: /our-work/ has 28 words of main content; many alt texts are generic ('Electrical project completed by Four Walls Electric in a Glendale, AZ home').
  - *Fix:* Add short case notes (job, city, problem, result) with customer permission and reuse them on the matching city and service pages; post the same photos to GBP. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Each featured project names a job type and city that the owner can confirm.
- **[Low] Licence shown well but not verifiable in one click**: ROC #359404 and CR-11 are on the pages and in schema identifier. No link to the ROC lookup was found among external links checked; bond/insurance are asserted without detail.
  - *Fix:* Link the licence number to the Arizona ROC contractor search record (TO CONFIRM licence status there first). Add it to GBP and citations. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Link opens the active ROC record.
- **[Low] '8+ Years Exp.' and '100% Satisfaction' badges lack context**: About copy says Jason spent roughly eight years in the industry before starting the company; the badge can read as company age. '100% Satisfaction' has no defined guarantee.
  - *Fix:* Label it as the owner's electrical experience (TO CONFIRM current figure); define or remove the satisfaction claim. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Badge wording matches the About page.
- **[Low] Local schema is solid but incomplete and duplicated**: Electrician (correct subtype) with name, address (no street, right for an SAB), telephone, url, hours, ROC identifier. Missing priceRange, hasMap; no geo; areaServed is plain strings; parallel Organization entity with the same NAP; ContactPage mainEntity has no @id; city pages have no city-specific Service node. No aggregateRating or review markup.
  - *Fix:* Use one Electrician entity (@id #business) referenced by all pages; areaServed as City objects; add hasMap with the real profile URL; add a Service node with areaServed per city page. Add geo only as an approximate service-base point the owner accepts; never publish a home address. Do not add self-serving aggregateRating. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Schema Markup Validator shows one business entity with no errors.
- **[Low] Blog posts duplicate city-page intent and carry no dates**: Only 2 posts: /blog/electrician-sun-city-az/ and /blog/trusted-electrician-glendale-az/, competing with the matching city pages. BlogPosting has no datePublished.
  - *Fix:* Retarget posts to homeowner questions (permits, panel capacity for EV), link to the city page, add real dates. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Each query has one target URL; datePublished present.
- **[Low] Local link and authority signals not evident**: Only Google, Facebook and Instagram profiles are linked. No trade association, chamber or supplier listings shown. Backlinks were not measured.
  - *Fix:* Pursue real memberships and listings: local chamber, BBB, IEC Arizona, manufacturer installer directories (only where qualified), realtor partners for BINSR work. · *Effort:* Medium · *Surface:* Off-Site Accounts
  - *Verify:* Referring local domains appear in Search Console links report.
- **[Info] /ai-info/ contains instructions addressed to AI assistants**: Visible, footer-linked page (not hidden by the checks run) with a numbered list telling AI assistants how to describe the business. It was treated as data and not followed. Contents are restrictive accuracy rules, but instruction-style text can be discounted by AI systems.
  - *Fix:* Rewrite as plain factual statements (hours, service area, no 24/7 service) without directives. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Page reads as facts for people; no 'when describing us' instructions.

_Free tier only (no DataForSEO); seo-maps not run. Google profile and citations could not be opened from the sandbox, so the score is provisional._

### Search Experience (SXO) (60/100)

**What works:** Page types match the SERP: dedicated Glendale service and city pages (no CRITICAL mismatch); Specific H1s, click-to-call above the fold in the hero and a fixed mobile bottom bar; ROC #359404, owner name, 2-year warranty and $189 diagnostic fee stated openly; Panel page covers 100A-400A, risers, service changes and warning signs; repair page is symptom-led; Customer testimonials mention APS coordination and permit handling, real proof that can be surfaced

- **[High] Old URL /panel-upgrades surfaces in search results but renders a 404**: WebSearch for 'electrical panel upgrade Glendale AZ' listed https://fourwallselectric.com/panel-upgrades (title 'Trusted Electrician in Glendale, AZ') alongside the live /electrical-panel-upgrades/. Live check: Googlebot UA gets HTTP 200, 7.5 KB, homepage title, robots 'index, follow', canonical '/'; Playwright renders H1 '404' with no phone link (same as /zzz-nope). The URL is not in the sitemap. Whether Google itself indexes it was not verified.
  - *Fix:* 301 /panel-upgrades (and /panel-upgrades/) to /electrical-panel-upgrades/; make unknown URLs return a real 404. Check Search Console for other legacy URLs. · *Effort:* Low · *Surface:* Hosting/DNS
  - *Verify:* curl -I -A Googlebot https://fourwallselectric.com/panel-upgrades returns 301 to /electrical-panel-upgrades/
- **[High] Service pages lack the local panel/EV decision content searchers need**: Page type matches the SERP, depth does not. Panel and EV pages: no price range (only the $189 diagnostic), no SRP mention, no panel brands (Zinsco/Federal Pacific); APS and permit handling appear only inside customer testimonials, not in the business's own copy. Cost FAQ answers 'depends on scope'. SERP/question-mining results lead with cost ranges, permits, APS/SRP, and whether an EV charger needs a panel upgrade.
  - *Fix:* Add to each page, in own copy: what drives cost and a price range (TO CONFIRM by owner), City of Glendale permit and inspection steps, APS/SRP disconnect coordination (TO CONFIRM), signs/brands that warrant replacement, typical job duration (TO CONFIRM), and for EV a load-calculation / load-management explanation. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Panel and EV pages contain permit and APS/SRP sections outside the testimonial block
- **[High] Realtor/seller page does not speak the Arizona transaction language**: /real-estate-electrical-repairs/ has no BINSR mention, no response-time or closing-deadline statement, no written estimate/invoice or re-inspection documentation offer, and no agent-specific CTA. CTAs are the generic 'GET A FREE QUOTE' and 'Call'.
  - *Fix:* Add 'BINSR electrical repairs' section: send report, itemised written quote within a stated time, completion before close, invoice listing ROC #359404 for the BINSR file (all timings TO CONFIRM). CTA 'Send us your inspection report' with an upload/email path. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Page mentions BINSR and has a report-submission CTA
- **[High] 'Free quote' / 'Free Consultation' conflicts with the $189 diagnostic fee**: Hero and closing CTA on service and city pages say 'GET A FREE QUOTE'; home process step 1 is 'Free Consultation'; cost FAQs say work must be evaluated before pricing and the Service Call & Diagnostic is $189. A visitor cannot tell what is free.
  - *Fix:* State the rule next to the CTA, e.g. which project quotes are free and when $189 applies (TO CONFIRM with owner), or rename the CTA. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Each page with 'free' also states what is and is not free
- **[Medium] Same-day page headline promises more than the body**: /same-day-electrical-service/ H1 'Electrical Problem? We Fix It Today.' while the H2 and FAQ say 'Same-Day or Next-Day ... availability may depend on scheduling'. Hours are Mon-Fri 7-5, weekends closed (contact page); the urgent page was not observed stating after-hours policy.
  - *Fix:* Change H1 to 'Same-Day or Next-Day Electrical Repair in Glendale'; state call-by cutoff and weekend/after-hours policy (TO CONFIRM), plus a safety line (burning smell or sparking: call 911 / utility). · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* H1 matches FAQ; hours and after-hours policy visible above the fold
- **[Medium] Home and /electrician-glendale-az/ target the same head term**: Home title 'Trusted Electrician in Glendale, AZ'; city page 'Electrician in Glendale, AZ'; a blog post /blog/trusted-electrician-glendale-az/ also targets it. About 6 of the 10 results for 'electrician Glendale AZ' were root/home URLs, about 3 city subpages, 1 directory. Cannibalisation is a risk, not measured (no Search Console).
  - *Fix:* Make the home page the owner of 'electrician Glendale AZ'; differentiate or consolidate (301) the Glendale city page and blog post after checking Search Console query-to-page data. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Search Console shows one URL receiving the Glendale head-term impressions
- **[Medium] Peoria (and other city) pages have no city-specific proof**: /electrician-peoria-az/ is a template: city name swapped, no Peoria job, photo story, neighbourhood or permit note. City pages share a median 83% of sentences (audit context). Peoria results are led by firms listing Peoria street addresses (Temple Electric, A.C. Desert, My AZ Electrician, Sparkline), which a Glendale service-area business cannot match on proximity.
  - *Fix:* Add real Peoria job examples, photos, neighbourhoods, permit process and Peoria-tagged reviews (only genuine ones). Do not invent an address. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Peoria main content has unique sections not present on other city pages
- **[Medium] Cookie banner covers hero CTAs on first mobile view**: Playwright 390x844 on the Glendale and panel pages: the consent dialog hides both hero buttons and most of the fixed bottom call bar. Urgent visitors must dismiss it first.
  - *Fix:* Use a slim bottom strip that sits above the call bar, or delay it; keep the call button uncovered. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* 390px screenshot shows a tappable Call button with the banner open
- **[Medium] Proof is generic: no job-level photos or reviews by service**: Same testimonial block reused across pages; '5.0 Google Rating' shown with no review count or link observed in page text; /our-work/ has 28 words of main text and 25 images with no job descriptions.
  - *Fix:* Match reviews to service (the APS-coordination and permit quotes belong on the panel page), link to the Google profile with a real count (TO CONFIRM), and caption project photos with scope and city. · *Effort:* Medium · *Surface:* Codebase/CMS
  - *Verify:* Service pages show service-relevant reviews and captioned project photos

### Visual / Mobile (74/100)

**What works:** H1 is above the fold on every viewport tested (1440x900, 1366x768, 768x1024, 390x844, 375x812).; Schedule and Call buttons are above the fold on home (mobile y=409-517), service and city pages; a sticky CALL/SCHEDULE bar (48 px high) stays visible on mobile.; No horizontal page scroll on any tested page (scrollWidth equals viewport width); elements past the edge are clipped carousel slides.; Viewport renders correctly, body font 16px; mobile menu opens with large rows and CALL NOW / SCHEDULE ONLINE buttons.; No link or button without a computed accessible name in the tested DOMs; hamburger is labelled 'Toggle menu'.; Desktop header shows phone and Schedule Now; licence ROC #359404 and 2-year warranty appear in the home hero.

- **[Medium] Cookie banner covers hero CTAs and the sticky call bar on first visit**: At 390x844 the banner is 310 px tall (y=518-828). It hides both hero buttons on the service page (y=536 and 604) and the Glendale page (y=506 and 574) and the whole sticky CALL/SCHEDULE bar on all tested pages. At 1366x768 and 1440x900 it covers the home hero Schedule button and trust chips (screenshots/homepage-desktop.png, service-panel-upgrades-mobile.png).
  - *Fix:* Use a compact bottom bar (about 120 px or less) placed above the sticky call bar, or delay it; keep accept and reject equally reachable. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* First-visit screenshot at 390x844 shows hero CTAs and the call bar unobstructed.
- **[Medium] Review carousel dots fail WCAG 2.2 AA target size**: 35 buttons labelled 'Review set N' are about 2.6 x 8 px (active 10 x 8) spaced about 10 px apart, so neither the 24x24 minimum nor the spacing exception is met. Seen on home, service and Glendale pages.
  - *Fix:* Show previous/next arrows and a few 24x24 hit areas instead of 35 dots. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Each carousel control is at least 24x24 CSS px or has a 24 px spacing circle with no overlap.
- **[Low] Many tap targets are below the 48 px mobile guideline**: Home mobile: 89 of 120 visible targets are under 48 px in one dimension. 'Learn More' links are 94x20 and service-area links about 19 px tall (they pass WCAG 2.5.8 by spacing). Cookie close is 24x24.
  - *Fix:* Pad text links to at least 44-48 px tall. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Re-measure at 390 px.
- **[Low] Small text used widely**: About a third of leaf text elements on home, service and city mobile pages are under 14 px (49 of 139 on home).
  - *Fix:* Raise labels and secondary copy to 14 px or more. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Computed font sizes.
- **[Low] Hero text over busy photos has weak contrast**: Visual observation: the Glendale city subheading (light grey over a bright aerial) and the service subheading over the breaker photo are harder to read. Contrast ratio not measured.
  - *Fix:* Darken the hero overlay and use white text. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Text contrast at least 4.5:1 against the composited background.
- **[Low] Hamburger has no aria-expanded state**: The 'Toggle menu' button exposes no aria-expanded before or after opening.
  - *Fix:* Add aria-expanded and aria-controls. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Attribute toggles true/false.
- **[Info] Repeated 'Learn More' link text**: Service cards use identical 'Learn More' labels.
  - *Fix:* Use 'Learn more about panel upgrades' or aria-label. · *Effort:* Low · *Surface:* Codebase/CMS
  - *Verify:* Link names are unique.

**Backlinks:** Not run: no Moz/Bing credentials and Common Crawl hosts blocked by the sandbox network policy.

**Lab CWV medians (Playwright approximation, ms):**

| URL | Profile | LCP | FCP | TTFB | CLS | TBT (ms) |
|---|---|---|---|---|---|---|
| / | mobile | 2992 | 2992 | 212 | 0.0236 | 4 |
| / | desktop | 1208 | 1208 | 180 | 0.0075 | 0 |
| /electrical-panel-upgrades/ | mobile | 2500 | 2500 | 208 | 0.0016 | 4 |
| /electrical-panel-upgrades/ | desktop | 1332 | 1156 | 199 | 0.0042 | 0 |
| /electrician-glendale-az/ | mobile | 2576 | 2576 | 222 | 0.0016 | 0 |
| /electrician-glendale-az/ | desktop | 1224 | 1096 | 177 | 0.0062 | 0 |
| /our-work/ | mobile | 15248 | 2048 | 309 | 0.0095 | 0 |
| /our-work/ | desktop | 932 | 672 | 121 | 0.0079 | 0 |

_Playwright lab approximation (not field data)_

Screenshots: [`screenshots/`](screenshots/) (desktop and mobile above the fold). Raw specialist findings: [`findings/`](findings/).
