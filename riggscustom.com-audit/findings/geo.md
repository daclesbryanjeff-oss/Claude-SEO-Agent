# AI search readiness: riggscustom.com (2026-12-29)

Score **50/100** (heuristic checklist, not a citation prediction). Citability 52, Structure 66, Multi-modal 40, Authority 30, Technical 58.

## AI crawler access (raw/robots.txt)

| Crawler | Governs | Status |
|---|---|---|
| OAI-SearchBot | ChatGPT search | Allowed via `*` |
| Claude-SearchBot | Claude search | Allowed via `*` |
| PerplexityBot | Perplexity | Allowed via `*` |
| GPTBot | OpenAI training | Allowed via `*` |
| ClaudeBot | Anthropic training | Allowed via `*` |
| Google-Extended | Gemini training/grounding, not AI Overviews | Allowed via `*` |
| Applebot-Extended | Apple training | Allowed via `*` |
| CCBot / cohere-ai | training | Allowed via `*` |
| Googlebot / Bingbot | Google AIO / Bing Copilot | Allowed (named) |

llms.txt: missing (404). RSL licensing: none seen in robots.txt. Rendering: server-side.

## What works

- Server-rendered HTML: page text and JSON-LD are present without JavaScript
- robots.txt allows all crawlers including OAI-SearchBot, Claude-SearchBot, PerplexityBot; homepage returned 200 and identical size to curl requests with AI bot user-agent strings (indicative only, not from real bot IPs)
- Consistent phone (480) 463-6651 and ROC #359112 across pages
- Named founder with a specific biography
- One H1 per page; service pages have question-style FAQs with short direct answers and matching FAQPage JSON-LD
- Images have alt text
- No hidden AI-directed instructions seen in the text reviewed

## Findings

### [Critical] Canonical tags point 16 pages to the homepage
Server HTML of /about, /services, /gallery, /testimonials, /contact, /locations, all 8 /locations/*, /privacy-policy and /terms-and-conditions declares canonical https://riggscustom.com/ (raw/crawl-summary.json raw_canonical). Search indexes that ground AI answers may drop these pages, including all city pages.

Fix (Low, Codebase/CMS): Emit a self-referencing canonical on every page. Verify: curl each sitemap URL; canonical equals the URL.

### [High] Identical testimonials relabelled by city on all 8 location pages
The same two quotes ('Sarah & Mike T.' kitchen; 'David R.' bathroom) appear on all 8 /locations/* raw pages, each attributed to that page's city (Gilbert, Chandler, Mesa, Tempe, Scottsdale, Queen Creek, Apache Junction, Phoenix). /testimonials places Sarah & Mike T. in Gilbert. This is a factual-accuracy and consumer-trust problem.

Fix (Low, Codebase/CMS): Owner to confirm each testimonial and the customer's real city; show it once with the true city and remove the rest. Verify: Each quote carries one city across the whole site.

### [High] Email links open a Gmail address while showing info@riggscustom.com
23 of 23 pages carry mailto:riggscustomrenovations@gmail.com; the header anchor in home.raw.html displays 'info@riggscustom.com' but links to the Gmail address. Each page also has a mailto:info@riggscustom.com. JSON-LD uses info@. TO CONFIRM which inbox is canonical.

Fix (Low, Codebase/CMS): Use one address for both link and text, preferably the domain address once confirmed to receive mail. Verify: grep mailto: returns one address.

### [High] Brand is not surfaced for brand or local queries in the proxy check
0 of 6 queries named the business or cited riggscustom.com (see queries). Brand queries returned similarly named firms (Riggs Construction, Riggs Restoration & Remodeling in Mesa, Riggs Custom Builders in Greenville SC). A supplementary search with the exact quoted name did find the site.

Fix (High, Off-Site Accounts): Build corroborating third-party profiles (Google Business Profile, BBB, Yelp, Houzz, Facebook, Instagram) with identical name, phone, address policy and URL; use the full name 'Riggs Custom Renovations' consistently. No change guarantees AI mentions. Verify: Re-run the same 6 queries on 2027-01-28.

### [High] Entity graph is thin: sameAs lists only BBB
Organization and HomeAndConstructionBusiness sameAs contain only the BBB URL, while the site links to Google Maps, Facebook and Instagram. No hasMap, no license identifier in JSON-LD. Non-home/service pages other than location pages have no JSON-LD; location pages use 'Riggs Custom Renovations' while home/service use '... LLC'.

Fix (Low, Codebase/CMS): Add the confirmed Facebook and Instagram URLs to sameAs (without fbclid), add hasMap with the Maps URL, ROC #359112 as identifier, one consistent name plus alternateName, and reuse the same @id sitewide. Verify: Validate JSON-LD on home; sameAs lists all live profiles.

### [High] Experience and volume claims are not reconciled with the license record surfaced off-site
Site says '15+ Years Experience' and 'Hundreds of Projects'; about page says Tanner started in construction at 15 and spent 8 years in project management (personal experience, not company age). A third-party directory (designingidea.com, seen via search summary, not fetched) reports 'AZ licensed since 2025', CR-61, expiring 2027-05-31. TO CONFIRM.

Fix (Low, Codebase/CMS): Owner to verify with AZ ROC; word claims precisely (e.g. founder's years in construction vs company founding year) and only publish project counts that can be substantiated. Confirm the license class covers the advertised full-home and commercial work. Verify: Claims match AZ ROC record and owner documentation.

### [Medium] Location pages are templated with little city-specific information
About 55% of sentences are identical between any two location pages; e.g. 'historic neighborhood or newer development' boilerplate is city-swapped. Little unique, citable local fact.

Fix (High, Codebase/CMS): Add real local content per city (completed projects with photos, permit process links, neighborhoods actually served). Consolidate pages that cannot be differentiated. Verify: Each city page has unique project and process facts.

### [Medium] Little quotable, specific information for buyer questions
No page gives price ranges, cost drivers, or process steps; the only concrete numbers found are timelines (bathroom 3-4 weeks, kitchen 6-8 weeks), a 2-year labor warranty, 24-hour reply and ROC number. The longest paragraphs are 50-96 words and most H2s are slogans rather than questions. The cost query was answered by other firms and marketplaces.

Fix (Medium, Codebase/CMS): Add direct-answer sections (40-60 word answer first) for cost, timeline, permits and warranty on service pages, using the company's own confirmed data. Verify: Service pages answer cost and permit questions with owner-verified figures.

### [Medium] Absolute and superlative claims
'guarantees your shower will never leak' (bathroom FAQ and JSON-LD) alongside a 2-year labor warranty; 'leading kitchen remodel contractor' and 'premier remodeling contractor' with no support.

Fix (Low, Codebase/CMS): Replace with verifiable statements (waterproofing system used, warranty terms). Verify: No unqualified guarantee or unsupported ranking claim.

### [Low] No authorship or dates
No datePublished/dateModified in any raw page; sitemap has no lastmod. The founder is named (Tanner Riggs), which is a strength. Person has no sameAs or job title.

Fix (Low, Codebase/CMS): Add Person jobTitle/url to the founder node and accurate dateModified/lastmod. Verify: Founder node and lastmod present.

### [Low] No video or off-site proof of work found
No YouTube channel or video embed observed; reviews widget is an iframe (home.html, links.riggscustom.com) whose content is not in server HTML. Images have alt text.

Fix (High, Off-Site Accounts): Publish real project walk-through videos and link them; keep key review text in HTML with true attribution. Verify: Video profile exists and is linked.

### [Low] Instagram link carries a tracking parameter
The site links instagram.com/riggscustomreno?fbclid=...

Fix (Low, Codebase/CMS): Use the clean profile URL. Verify: No fbclid in links.

### [Low] robots.txt has no Sitemap line
raw/robots.txt allows all agents; no AI-specific rules and no Sitemap directive. OAI-SearchBot, Claude-SearchBot and PerplexityBot are allowed via '*'.

Fix (Low, Hosting/DNS): Apply fixes/03-robots-or-llms.txt. Verify: robots.txt contains Sitemap:.

### [Info] llms.txt is missing
/llms.txt returns 404 (checked live). Optional; no Google Search ranking weight.

Fix (Low, Hosting/DNS): Optional: publish the draft after confirming TO CONFIRM items. Verify: GET /llms.txt returns 200 text/plain.

### [Info] Self-serving Review markup
Home and service pages mark up first-party testimonials as Review of the business; not eligible for review rich results.

Fix (Low, Codebase/CMS): Remove the Review node or keep only if genuine, without expecting stars. Verify: No self-serving Review node.

## Search & Entity Grounding Check (WebSearch Proxy)

Point-in-time proxy check using the WebSearch tool (US-only), not a live ChatGPT, Perplexity, Gemini or AI Overviews measurement. Results vary by model, session and location; directional only. Sources are as returned by the tool. Recheck 2027-01-28.

| Query | Type | Brand mentioned | Site cited | Top sources | Notes |
|---|---|---|---|---|---|
| Riggs Custom Renovations | Brand | No | No | homeadvisor.com/rated.RiggsConstruction.37749676.html, homeadvisor.com/rated.RiggsRenovating.161359866.html, guildquality.com/RiggsMartin | Only similarly named businesses; answer said no business by this name was found. |
| Riggs Custom Renovations Chandler AZ | Brand | No | No | buildzoom.com/contractor/riggs-restoration-remodeling, homeguide.com/az/chandler/home-remodeling, phxhomeremodeling.com/general-contractor-chandler-az/ | Not found; possible confusion with Riggs Restoration & Remodeling (Mesa). |
| kitchen remodeling Chandler AZ | Category | No | No | phxhomeremodeling.com/kitchen-remodel-in-chandler/, bbb.org/us/az/chandler/category/kitchen-remodel, match.angi.com | Phoenix Home Remodeling and directories dominate. |
| bathroom remodel Gilbert AZ | Category | No | No | thumbtack.com/az/gilbert/bathroom-remodeling, thisoldhouse.com/near-me/arizona/gilbert/bathroom-remodeling, phxhomeremodeling.com | Not present. |
| home remodeling contractor Chandler | Use-Case | No | No | angi.com/companylist/us/az/chandler, thumbtack.com/az/chandler/remodeling-contractors, houzz.com | Not present. |
| how much does a bathroom remodel cost in Chandler AZ | Use-Case | No | No | thisoldhouse.com/near-me/arizona/chandler/bathroom-remodeling, blockrenovation.com, phxhomeremodeling.com/bathroom-remodel-chandler/ | Site has no cost content. |

Factual errors: none observed about this business (it was not described). Exact-phrase follow-up searches (not scored) surfaced riggscustom.com, a BuildZoom listing, bestofarizona.net and designingidea.com.

## Off-site entity matrix

| Platform | Links to site | Name match | Name / phone / address observed | Status | Notes |
|---|---|---|---|---|---|
| Website (https://riggscustom.com/) | self | canonical | Riggs Custom Renovations LLC (also 'Riggs Custom Renovations') / (480) 463-6651 / Chandler, AZ (no street) | observed in saved pages | ROC #359112; info@ text with Gmail mailto |
| Google Maps (https://maps.app.goo.gl/92hUmzPyTTKjybxw6) | unverified | unverified | not observed / not observed / not observed | TO CONFIRM | Host not fetchable; profile contents unverified. Site shows '5.0 Rating' beside a Google icon. |
| BBB (https://www.bbb.org/us/az/tempe/profile/general-contractor/riggs-custom-renovations-llc-1126-1000162621) | unverified | slug matches | riggs-custom-renovations-llc (from URL slug) / not observed / Tempe, AZ (from URL path only) | TO CONFIRM | Not fetched; rating and accreditation not observed. City differs from site's Chandler. |
| Facebook (https://www.facebook.com/RiggsCustomRenovations) | unverified | handle matches | not observed / not observed / not observed | TO CONFIRM | Not fetched; not returned by search. Not in sameAs. |
| Instagram (https://www.instagram.com/riggscustomreno) | unverified | abbreviated handle | not observed / not observed / not observed | TO CONFIRM | Not fetched; not returned by search. Not in sameAs. |
| BestOfArizona directory (https://bestofarizona.net/chandler/home-remodeling/riggs-custom-renovation/) | yes (per summary) | singular variant | Riggs Custom Renovation (singular) / (480) 463-6651 / 2450 S Gilbert Rd #100, Chandler, AZ 85286 | TO CONFIRM | Search summary only. Reports 5.0 from 23 Google reviews and also says no reviews; unverified. A law firm is also listed at Suite 100 (MapQuest). Address TO CONFIRM. |
| BuildZoom (https://www.buildzoom.com/contractor/riggs-custom-renovation-llc) | unverified | singular variant | Riggs Custom Renovation LLC (singular) / not observed / Tempe, AZ | TO CONFIRM | Search summary only; license matches ROC #359112 per summary. |
| DesigningIdea (https://designingidea.com/contractors/company/riggs-custom-renovation/) | unverified | singular variant | Riggs Custom Renovation (singular) / not observed / not observed | TO CONFIRM | Search summary only: CR-61, active, expires 2027-05-31, licensed since 2025. |
| Yelp / Houzz / Angi (none) | n/a | n/a | not observed / not observed / not observed | not found | No profile for this business surfaced in searches; absence is not proof none exists. |

Contradictions:
- Name: 'Riggs Custom Renovations' (site) vs 'Riggs Custom Renovation' (BuildZoom, BestOfArizona, DesigningIdea)
- Location: Chandler (site schema) vs Tempe (BBB URL, BuildZoom); street address 2450 S Gilbert Rd #100 appears on a directory but not on the site
- Email: visible info@riggscustom.com vs linked riggscustomrenovations@gmail.com
- Testimonials: same two quotes attributed to 8 different cities
- Experience: '15+ Years' marketing claim vs directory 'licensed since 2025' (different measures; wording TO CONFIRM)
- Note: '18+' in terms is the SMS age requirement, not an experience claim; it is not a contradiction

## Platform readiness (qualitative)

- Google AI Overviews: crawlable, but the canonical defect puts 16 pages at risk.
- ChatGPT / Perplexity: bots allowed; weak third-party corroboration and no brand hit in the proxy.
- Bing Copilot: allowed; same canonical and entity limits; Bing Places not checked.

## Top 5 changes

1. Self-canonicals (Low, Codebase/CMS)
2. Fix relabelled testimonials and the mailto mismatch (Low, Codebase/CMS)
3. Confirm name, address, license claims; align directories (Medium, Off-Site Accounts)
4. Complete sameAs and entity schema (Low, Codebase/CMS)
5. Add owner-verified cost, permit and project content (Medium-High, Codebase/CMS)
