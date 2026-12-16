# SXO findings: prestigeazcarpentry.com

SXO Gap Score: 42/100 (estimate)

## Lead finding
The canonical loop (nearly all pages point to /contact) is the primary problem. In 4 SERP checks the real domain did not appear, but app.gohighlevel.com/v2/preview/* copies of its pages did. Mismatch severity: page type is ALIGNED (contractor service pages match the contractor slots), but visibility is CRITICAL.

## SERP summary
| Query | Dominant types | Notes |
|---|---|---|
| framing contractor Tucson | Directories (BBB, Thumbtack, Angi, HomeAdvisor, BuildZoom) | GHL preview copies of this site |
| custom home framing Tucson AZ | Contractor pages, BBB, Thumbtack, Houzz | Questions: licence, timeline |
| commercial framing contractor Tucson | Contractor pages, BBB, BlueBook | Few direct competitors |
| home addition contractor Tucson | HomeAdvisor, Angi, Thumbtack, Houzz | Cost ranges; general contractors, not framers |

SERP features: PAA, AI Overview, featured snippet, video and local pack could not be observed (WebSearch hides them). Consensus: directory/marketplace roughly 60%, contractor page 40% (estimate).

## User stories
1. As a custom home builder/GC I need a framing sub who can handle 6,500+ sq ft homes, so I look for proof and a quick bid route (signal: directories list licence/reviews).
2. As a homeowner adding a room I want an all-in contractor with cost ranges (signal: HomeAdvisor/Angi cost data).
3. As a commercial TI project manager I need ROC, insurance and TI references (signal: BlueBook, BuildZoom licence pages).
4. As anyone vetting I verify the ROC number (signal: every result suggests it).

## Findings
- **[Critical] Canonical loop hides every money page from the SERP**: Every crawled page except /MaranaAZ and /contact canonicalizes to /contact, and those two point to /about (crawl-summary.json). /CustomHomeFraming, /TucsonAZ, /commercialframing and /homeadditions all tell Google to index /contact instead. In the 4 test SERPs, Google instead surfaced app.gohighlevel.com/v2/preview/* copies of this site's pages (framing, custom home, commercial, FAQ, projects) and not prestigeazcarpentry.com itself. The domain was not visible for any of the 4 queries. Fix: Give each page a self-referencing canonical, or remove the canonical override in the GoHighLevel SEO settings. Then request indexing for the service and city pages. Check whether the app.gohighlevel.com preview URLs can be blocked or noindexed, or redirected.
- **[High] Page-type fit is good but invisible: contractor service pages compete with directories**: Top results for the 4 queries are directories and lead marketplaces (BBB, Thumbtack, Angi/HomeAdvisor, BuildZoom, Houzz, BlueBook) plus a few contractor sites. This site is a contractor homepage and service-page set, which is the right type for the contractor slots. Directory-dominated SERPs mean the site also needs off-site profiles to be visible. Fix: Fix canonicals first. Then claim or complete BBB, Thumbtack, Houzz, BuildZoom and BlueBook listings with the same NAP and the ROC number.
- **[High] ROC number is inconsistent on the homepage**: Homepage shows 'ROC 262618' in the hero (4 occurrences) and 'ROC 362618' elsewhere (12 occurrences, and on all other pages). A GC or homeowner checking the AZ ROC licence would find a mismatch, which damages trust on the page that matters most for B2B vetting. Fix: Correct the hero text. Verify the licence number on the AZ Registrar of Contractors site (TO CONFIRM which is right).
- **[Medium] Two phone numbers split the call action**: Header shows (520) 675-5151; a tel link on home, contact and CustomHomeFraming uses (520) 445-5824. Contractors hiring a sub want one quick number to call. Fix: Use one number in all tel links and in schema (TO CONFIRM which).
- **[Medium] Site serves builders/GCs better than homeowners; homeowner journey is thin**: /CustomHomeFraming and /commercialframing speak to builders ('Why Builders Choose Our Framing Services', 'work efficiently alongside general contractors'). The /homeadditions and /renovation pages are about framing only. A homeowner searching 'home addition contractor Tucson' wants a full-service design-build contractor, and those SERPs are dominated by HomeAdvisor/Angi/Houzz with cost ranges. A framing-only sub does not fit that intent and will convert poorly. No pricing or cost guidance and no process or timeline on the addition page. There is no FAQPage markup on /FrequentlyAskedQuestions. Fix: Decide the primary audience. Position /homeadditions as 'framing for additions, working with your GC or designer' and add a short 'who we work with' block. Add a B2B block (plan review, crew size, schedule, insurance certificate, bid request) to the commercial and custom pages.
- **[Medium] Estimate form is long and asks for a project start date and a description; there are no B2B shortcuts**: The form on the home and contact pages has 8 required fields (name, last name, phone, email, city, start date, project type, description) plus SMS consent text. A GC wants to send plans or an invite to bid. The widget did not load in our render (blocked host), so this is from the DOM labels only. Fix: Add a 'Send plans / invite to bid' option (email or upload). Reduce required fields. Test the form live.
- **[Medium] Proof is weak or off-target**: Testimonials on every page. One review mentions 'Do It All Contracting', another company, and none names a builder or project. The '500+ Structures Framed' and 'dozens of custom homes 6,500 to over 16,000 sq ft' claims have no project evidence. /OurProjects has 23 images, 3 without alt, and no JSON-LD. Service pages have 3 images each, all without alt. Fix: Add named project cards (type, sq ft, city, builder). Use only claims you can support (TO CONFIRM). Fix the review that names another company.
- **[Medium] Thin differentiation on 9 city pages**: City pages (Marana, Tubac, Nogales, Vail, Green Valley, Rio Rico, Benson, Sahuarita, Phoenix Valley) share ~610-710 words with the same template and the same title pattern. The Phoenix Valley page claims service about 100+ miles away. Template pages with different place names add little for users. Fix: Add local detail (permits, typical building types, nearby projects), or consolidate the weakest pages.
- **[Low] Duplicate URLs and heading problems**: / and /home identical; /Renovation vs /renovation; /HomeAdditions vs /homeadditions. Homepage and /contact have 3 H1s; /sahuarita has 0. Fix: 301 the duplicates. One H1 per page.

## Notes
- SXO Gap Score estimate 42/100: page type 11/15, depth 8/15, UX 8/15, schema 6/15, media 4/15, authority 3/15, freshness 2/10. Scores are judgement from the corpus, not measured.
- SERP evidence is from WebSearch snippets only. Live PAA, AI Overview and featured snippet boxes could not be seen. Question-mining fallback: the questions seen were about licence verification, cost ranges (HomeAdvisor $22,752-$59,505 for additions, may be outdated), timelines and references.
- Persona scores (out of 100) for home / CustomHomeFraming / TucsonAZ / contact: GC hiring a framing sub 62/68/60/50; custom home builder 60/72/58/48; homeowner adding a room 45/40/45/55; commercial TI project manager 58/50/55/48. The weakest persona is the homeowner. The lowest page for B2B is /contact because it has no bid or plans option and shows two phone numbers.
- Limitations: no local DNS, so no live render. Widgets and forms were blocked. No rankings, traffic, or Search Console data. No wireframes were requested.
