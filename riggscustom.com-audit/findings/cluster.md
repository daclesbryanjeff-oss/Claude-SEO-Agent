# Cluster and keyword gap findings

Score: 42/100 (judgement). Unmeasured: no volume, difficulty, CPC or position. 10 WebSearch queries; no autocomplete.

## Findings
- **Critical**: City pages canonicalize to the homepage. All 8 /locations/* pages (and /locations) declare canonical https://riggscustom.com/ (raw/crawl-summary.json raw_canonical), so city keywords have no declared indexable target. Fix: Self-canonicalize each page.
- **High**: Homepage, /services and /locations/chandler overlap on Chandler remodeling. Home and /services and /locations share the title 'Home Remodeling Contractor Chandler AZ | Riggs Custom'; /locations/chandler targets 'Home Remodeling Chandler AZ'. Cannibalization risk, not measured. Fix: Home owns the head term; retitle /services and /locations; make the Chandler page about Chandler projects, permits and neighborhoods.
- **High**: No cost content. No dollar figures in server HTML; cost queries are served by directories and competitors. Fix: Publish cost guides from real job data (TO CONFIRM).
- **High**: Templated city pages. About 55% of sentences identical between any two city pages (audit context); 668-685 words each. Fix: Add city-specific projects, reviews and facts.
- **Medium**: Little project-level proof. Gallery is 224 words with category labels; testimonials page has 4 quotes. Fix: Add case studies.
- **Medium**: Brand search did not surface the business. Query 'Riggs Custom Renovations Chandler AZ reviews' returned similarly named firms only. Single US-only search; not proof of non-indexing. Fix: Check indexing in Search Console; strengthen listings.

## Keyword opportunities
|Keyword|Intent|Target|Coverage|Priority|
|-|-|-|-|-|
|home remodeling contractor Chandler AZ|transactional|/|Targeted by home title and H1; /services, /locations and legal pages reuse the same title|High|
|home remodeling Chandler AZ|commercial|/locations/chandler|Templated page; canonical points to homepage; overlaps the homepage, so give it distinct local proof|High|
|kitchen remodel Chandler AZ|transactional|/services/kitchen-remodeling|Dedicated page, self-canonical; no prices or project case studies|High|
|bathroom remodel Chandler AZ|transactional|/services/bathroom-remodeling|Dedicated page, self-canonical; no prices or project case studies|High|
|bathroom remodel Gilbert AZ|transactional|/locations/gilbert|Partial: generic city page, canonical points to homepage|High|
|tub to walk-in shower conversion Gilbert / East Valley|transactional|new: /services/walk-in-showers|Section only on bathroom page|High|
|kitchen remodel cost Chandler AZ|informational|new: /guides/kitchen-remodel-cost-chandler|Missing|High|
|bathroom remodel cost Gilbert / East Valley|informational|new: /guides/bathroom-remodel-cost-east-valley|Missing|High|
|do I need a permit to remodel a kitchen or bathroom in Chandler|informational|new: /guides/chandler-remodel-permits|Thin: one FAQ on the Chandler location page|Medium|
|whole home remodel Chandler AZ|transactional|/services/full-home-renovation|Dedicated page; no cost or phasing detail|High|
|whole home remodel cost and timeline East Valley|informational|/services/full-home-renovation|Partial: timeline FAQ; no cost content|Medium|
|general contractor Chandler AZ|commercial|/services/full-home-renovation|Partial: phrase not a page target|Medium|
|design-build remodeler Gilbert Mesa AZ|commercial|/about|Partial: 'design-build' used on kitchen page; no process page|Medium|
|home remodeling Gilbert AZ|transactional|/locations/gilbert|Templated; canonical points to homepage|High|
|home remodeling Mesa AZ|transactional|/locations/mesa|Templated; canonical points to homepage|Medium|
|cabinet painting Chandler AZ|transactional|/services/interior-painting|Section and timeline FAQ only|Medium|
|LVP flooring installation Chandler AZ|transactional|/services/flooring|Covered as a section and FAQ|Medium|
|commercial tenant improvement contractor Chandler AZ|transactional|/services/commercial-renovation|Dedicated page; no commercial projects shown in gallery or testimonials|Low|
|licensed remodeling contractor East Valley ROC|commercial|/about|ROC #359112 shown site-wide; no ROC lookup link observed in text reviewed (TO CONFIRM)|Low|
|Riggs Custom Renovations reviews|navigational (tracking only)|/testimonials|Page has 4 quotes; canonical points to homepage; site and profiles did not surface in the one brand search|High|

## Questions (question-mining fallback, not live PAA)
- How much does a kitchen remodel cost in Chandler? -> new: /guides/kitchen-remodel-cost-chandler (answered: False; search: cost pages in results)
- How much does a guest or primary bathroom remodel cost in Gilbert? -> new: /guides/bathroom-remodel-cost-east-valley (answered: False; search: competitor cost figures in results)
- How much does a whole-home remodel cost? -> /services/full-home-renovation (answered: False; search: competitor cost figures in results)
- Do I need a permit to remodel a kitchen or bathroom in Chandler? -> new: /guides/chandler-remodel-permits (answered: partial (location page FAQ on who handles permits); search: City of Chandler permit manual and third-party permit page)
- Does my HOA need to approve an interior remodel? -> new: /guides/chandler-remodel-permits (answered: False; search: competitor claim in Gilbert results)
- How long does a remodel take? -> / (answered: True; site: home FAQ)
- How long does a full kitchen remodel take? -> /services/kitchen-remodeling (answered: True; site: kitchen FAQ)
- Can you convert my bathtub into a walk-in shower? -> new: /services/walk-in-showers (answered: True; site: bathroom FAQ)
- How long does a tub-to-shower conversion take? -> new: /services/walk-in-showers (answered: False; search: review and HomeAdvisor themes)
- Do I need to move out during a full home renovation? -> /services/full-home-renovation (answered: True; site: full-home FAQ)
- Should I paint or replace my kitchen cabinets? -> /services/interior-painting (answered: partial; inferred: from cabinet painting section)
- What warranty do you offer and what does it cover? -> / (answered: partial (2-year labor claim; no written terms page); site: home FAQ)
- How do I verify an Arizona contractor's ROC license? -> /about (answered: False; search: advice repeated in result summaries)

## Competitors (claims are self-reported, unverified)
Real remodelers recurring in this audit's WebSearch results for East Valley queries: Phoenix Home Remodeling (most frequent, across Chandler, Gilbert and Mesa queries) and Premier Design-Build-Remodel (Mesa, design-build query). Not a ranking measurement. Competitor facts come from search-result summaries and listings, are self-reported and unverified; competitor pages were not fetched (host blocked).

- Phoenix Home Remodeling (https://phxhomeremodeling.com/): Self-reported: Chandler base, ROC #313636, 4.9 stars across 200+ reviews, 2-year labor warranty, $20,000 project minimum. City and service pages and named project stories appear in results.
- Premier Design-Build-Remodel (https://www.houzz.com/pro/premierdesignbuildremodel/): Self-reported via Houzz and listing sites: Mesa, since 1994, family-owned, 10-year labor warranty, casitas and additions. Listing/name overlap with 'Premier Kitchen and Bath'. Own website not seen.

|Dimension|Riggs|Phoenix Home Remodeling|Premier Design-Build-Remodel|
|-|-|-|-|
|Local landing pages|8 templated city pages (about 55% shared sentences), canonicalized to home|City x service pages for Chandler, Gilbert, Mesa surfaced (self-published)|Not observed (only listings seen)|
|Cost / pricing clarity|No dollar figures found in server HTML|Self-reported ranges (whole home $150K-$300K) and $20,000 minimum|Not observed|
|Project proof|Gallery of category-labeled images; 4 first-name testimonials|Named homeowner project pages in Chandler and Gilbert (self-published)|Not observed|
|Reviews|'5.0 Rating' claim on home with no source link seen in page text (TO CONFIRM)|Self-reported 4.9 across 200+|Listing reports BBB A+; review count not observed|
|Warranty|2-Year Labor Warranty (self-reported)|2-year labor warranty (self-reported)|10-year labor warranty (self-reported via listings)|
|Third-party presence|Own site and profiles did not surface in the brand search|Houzz, Alignable, Builder, Patch listings surfaced|Houzz, MapQuest, Lantern, HomeAdvisor listings surfaced|

## Content gaps
|Topic|Priority|Effort|Coverage|Recommendation|
|-|-|-|-|-|
|City pages indexable and unique|Critical|Medium|8 pages exist; canonical to home; templated|Fix canonicals first, then add per-city projects, permit office facts and reviews. Do not add more city pages until then.|
|Remodel cost guides (kitchen, bath, whole home)|High|Medium|None|Publish ranges from Riggs' own job data (TO CONFIRM); do not copy third-party figures.|
|Project case studies|High|Medium|Gallery images with category labels only|One page per real job: city, scope, duration, photos, client permission; link from service and city pages.|
|Walk-in shower / tub-to-shower|High|Low|Section and FAQ on bathroom page|Dedicated page with options, pan type, timeline, accessibility.|
|Permits and HOA|Medium|Low|One short FAQ per city page|Guide citing City of Chandler sources; verify every rule with the city.|
|Off-site listings and reviews|High|Medium|Brand search showed only unrelated Riggs-named firms; Google/BBB/social links exist on site|Verify Google Business Profile, claim Houzz/Angi/HomeAdvisor, request reviews.|
|Warranty, process and licensing page|Medium|Low|2-Year claim without terms|Publish written terms, process steps, ROC verification link.|
|Cabinet painting vs replacement|Low|Low|Section only|Comparison article linking painting and kitchen pages.|

## Hub and spoke (not SERP-overlap validated)
- /services/kitchen-remodeling: kitchen cost guide, cabinet painting vs replacement, kitchen case studies
- /services/bathroom-remodeling: walk-in showers, bathroom cost guide, bathroom case studies
- /services/full-home-renovation: whole-home cost and timeline, Chandler permits and HOA guide, full-home case studies

## Notes
- 10 WebSearch queries used; autocomplete not used
- phxhomeremodeling.com WebFetch failed (host not resolvable/allowed); allow it in network settings for a page-level comparison
- Home page shows both '15+ Years' and '8 years' of project management: TO CONFIRM
- No volumes, difficulty or positions; connect GSC for measurement
