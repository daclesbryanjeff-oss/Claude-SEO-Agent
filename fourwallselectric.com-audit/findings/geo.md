# GEO / AI Search Readiness: fourwallselectric.com (2026-12-31)

Score: **56/100** (heuristic checklist, not a predicted citation rate)

| Dimension | Weight | Score |
|---|---|---|
| citability | 25% | 55 |
| structural readability | 20% | 65 |
| multi modal | 15% | 35 |
| authority brand | 20% | 40 |
| technical accessibility | 20% | 80 |

## AI crawler access (raw/robots.txt)
| Bot | Governs | Status |
|---|---|---|
| OAI-SearchBot | ChatGPT Search | Allowed (via *) |
| Claude-SearchBot | Claude search | Allowed (via *) |
| PerplexityBot | Perplexity | Allowed |
| Googlebot / Bingbot | Google Search and AI Overviews / Bing and Copilot grounding | Allowed |
| GPTBot, ClaudeBot | Training | Allowed |
| ChatGPT-User, Claude-Web | User-triggered / legacy token | Allowed |
| Google-Extended | Gemini/Vertex training and grounding | Allowed |
| Applebot / Applebot-Extended | Siri, Spotlight, Safari / Apple training | Allowed |
| CCBot, cohere-ai, Bytespider, Amazonbot | Training and other | Allowed |

RSL 1.0: none found (/license.xml 404, no License line). Browser-navigation requests receive an empty client-rendered shell (raw/shell.html); crawlers and curl receive prerendered HTML.

## llms.txt, llms-full.txt, /ai-info/
- llms.txt (3.7 KB): present, well formed, facts match the site. No instructions to AI. Omits the blog. No Google ranking weight.
- llms-full.txt (6.4 KB): present. Facebook URL differs from the site's; two navigation labels are inaccurate; "CR-11 (Residential and Commercial)" sits beside residential-only positioning (TO CONFIRM).
- /ai-info/: indexable, footer-linked, visible. The facts, services and FAQ are useful. The closing "Guidance for AI Assistants" section is AI-directed instruction text (integrity finding, Medium). It tells assistants how to describe the company and what to emphasize and mention. It was not followed. Its "do not invent ratings or addresses" lines are cautionary, but the same section also steers emphasis, so remove it. No hidden text or inline hiding styles found on the page.

## Citability and structure
- Good: clear H1s, service definitions near the top, visible FAQ answers, concrete licence, fee and warranty facts.
- Weak: few passages of 40+ words on service and city pages; templated duplication; no tables; FAQ questions are buttons rather than headings; blog posts undated; /our-work/ has about 28 words of main text; no video found.
- Platform readiness (qualitative): Google AI Overviews and Bing Copilot: reachable, weak corroboration. ChatGPT and Perplexity: reachable, thin third-party footprint. No numeric platform scores (no measurement tool).

## Search & Entity Grounding Check (WebSearch Proxy)
Tested 2026-12-31. Recheck **2027-01-30** with the same queries. Point-in-time WebSearch check (US). LLM and search answers are non-deterministic and vary by model, session and location. This is directional evidence, not a ranking metric or a measurement of any assistant. Result text was summarized from search snippets.

| Query | Type | Appeared | Domain cited | Sources | Factual errors |
|---|---|---|---|---|---|
| Four Walls Electric Glendale AZ | Brand | Yes | Yes | local.yahoo.com, yelp.com/biz/four-walls-electric-glendale, buildzoom.com/contractor/four-walls-electric-llc, 602electric.com, fourwallselectric.com/electrical-panel-upgrades/, fourwallselectric.com/pool-spa-electrical/, bizprofile.net, fourwallselectric.com/lighting-ceiling-fans/, fourwallselectric.com/whole-home-surge-protection/, www.fourwallselectric.com | Listings show a street address the site does not publish; the state-filing aggregator shows a different one; listings mention emergency service and free estimates, which the site does not offer in those words. |
| electrician Glendale AZ | Category | No | No | mistersparky.com, expressairandelectric.com, glendaleazelectrician.com, orangegatorelectric.com, domecoelectric.com, javielectric.com, expertise.com, sunvalleyelectricalllc.com, streamlineelectricalllc.com, nextlevelelec.com | None observed (brand absent) |
| panel upgrade Glendale AZ | Use-Case | Yes | Yes | resarizona.com, cbrothers.com, 4sonselectrical.com, fourwallselectric.com/electrical-panel-upgrades/, domecoelectric.com, sunvalleyelectricalllc.com, serviceagent.ai, jpelectric.biz, phxazelectrician.com | None observed |
| EV charger installation Glendale AZ | Use-Case | No | No | cbrothers.com, connectelectricsolutions.com, drvoltelectric.com, jenoselectricllc.com, onewayelectric.com, nextlevelelec.com, justrightphx.com, chargehomesolutions.com, phxazelectrician.com | None observed (brand absent) |
| Jason Walls electrician | Brand | Yes | Yes | zoominfo.com (namesake, Australia), x.com/walls_jason1 (namesake, Kentucky), evchargeright.com (namesake, Kentucky), fourwallselectric.com/electrician-surprise-az/, fourwallselectric.com/electrician-peoria-az/, fourwallselectric.com/electrician-sun-city-az/ | Namesake ambiguity: at least three electricians named Jason Walls (Arizona, Kentucky, Australia). No false fact about the Arizona owner observed. |
| Four Walls Electric reviews BBB Yelp ROC 359404 | Brand | Yes | Yes | yelp.com, nextdoor.com/pages/four-walls-electric-llc-glendale-az/, buildzoom.com, 602electric.com, www.fourwallselectric.com, fourwallselectric.com (service and city pages) | 602electric shows 5 stars from 23 reviews (directory figure, not verified); no BBB profile surfaced. |

## Off-Site Entity Matrix (WebSearch snippets only)
| Platform | URL | Links to site | Name match | Facts | Notes |
|---|---|---|---|---|---|
| Google Business Profile | https://share.google/irUPjsYdrE3FLVvr5 | unknown | unknown | not verified | Declared in sameAs. No profile surfaced in any WebSearch result. A share.google short link is not a stable profile identifier. Site claims 5.0 Google Rating; not verified. |
| Facebook | https://www.facebook.com/profile.php?id=61577646056153 | unknown | unknown | conflict on site | Did not surface in search. llms-full.txt gives a different URL, /fourwallselectric/. |
| Instagram | https://www.instagram.com/fourwallselectric/ | unknown | unknown | not verified | Declared in sameAs and llms-full.txt; did not surface in search. |
| BBB | none | - | - | no listing surfaced | Absence from search does not prove no listing exists. |
| Yelp | https://www.yelp.com/biz/four-walls-electric-glendale | unknown | yes | conflicts | Unclaimed. Snippet: 3820 W Happy Valley Rd; weekdays 7-5 and Saturday 8-3 (site: Mon-Fri only). |
| Arizona ROC record | https://roc.az.gov/ | n/a | yes | consistent (secondhand) | ROC site record not retrieved. BuildZoom shows #359404 Active, Specialty Dual. |
| Housecall Pro | https://book.housecallpro.com/book/Four-Walls-Electric-LLC/f3192ed0215949ab9cdce9b1f65fe43b?v2=true | unknown | yes (URL slug only) | not verified | Host blocked; no search result. |
| BuildZoom | https://www.buildzoom.com/contractor/four-walls-electric-llc | unknown | yes | address differs from site | Active licence; suite-numbered Happy Valley Rd address; no reviews there. |
| 602electric | https://602electric.com/electricians/four-walls-electric-llc-az/ | unknown | yes | conflicts | Snippet: free estimates, emergency services; 5 stars / 23 reviews. |
| Nextdoor | https://nextdoor.com/pages/four-walls-electric-llc-glendale-az/ | unknown | yes | phone consistent | Hours not seen. |
| BizProfile (state filing aggregator) | https://www.bizprofile.net/az/glendale/four-walls-electric-llc | unknown | yes | address differs | Different 85310 street address (not repeated here); formation date 2024-12-10. |

### Fact contradictions
- Address: site publishes only Glendale, AZ 85310; Yelp and BuildZoom show a suite-numbered W Happy Valley Rd address; the state-filing aggregator shows a different street address.
- Hours: site and llms-full.txt say Monday-Friday only (llms-full: closed weekends); Yelp snippet shows Saturday 8:00-15:00.
- Offers: 602electric snippet says free estimates and emergency service; site states a $189 diagnostic and no 24/7 service.
- On site: home process step 'Free Consultation' next to a $189 Service Call & Diagnostic, with no explanation of which is free.
- On site: Facebook URL in llms-full.txt (/fourwallselectric/) differs from sameAs and footer (profile.php?id=61577646056153).
- On site: '8+ Years Exp.' tile is unlabelled; About says roughly eight years in the industry BEFORE starting the company; aggregator shows formation 2024-12-10.

Brand mentions: no YouTube, Reddit or Wikipedia presence surfaced in these searches (they were not searched specifically, so treat as unmeasured). Namesake risk for "Jason Walls": pair the name with "Four Walls Electric, Glendale, AZ" on profiles.

## Findings

### [High] Third-party listings conflict with the site on address, hours and offers
See offsite_entity.fact_contradictions (Yelp, BuildZoom, 602electric, BizProfile snippets).
Fix: Owner confirms address policy, Saturday hours and estimate/emergency offers; claim Yelp; correct directories. (effort Medium, Off-Site Accounts). Check: Re-search the brand; listings match the site.

### [High] Absent for 'electrician Glendale AZ' and 'EV charger installation Glendale AZ'
0 of 2 queries surfaced the brand; competitor sites, expertise.com and directories fill results. Surfaced for panel upgrade.
Fix: Build third-party corroboration (Google, Yelp, BBB, directories, real reviews) and add real project evidence to the EV and Glendale pages. No outcome is guaranteed. (effort High, Off-Site Accounts). Check: Re-run the same 6 queries on 2027-01-30.

### [Medium] AI-directed instructions published on /ai-info/ (integrity)
Visible, indexable section 'Guidance for AI Assistants' tells assistants how to describe the business and what to emphasize, highlight and mention; page intro and meta description address AI models. Not hidden; no cloaking found. It was not followed in this audit.
Fix: Delete the guidance section and the AI-addressed intro and meta wording; keep the factual tables and FAQ as a human-readable company facts page. (effort Low, Codebase/CMS). Check: Page HTML contains no imperative text addressed to AI.

### [Medium] Home 'Free Consultation' step sits beside a $189 diagnostic fee
pages/home.raw.html process: Free Consultation; same page lists Service Call & Diagnostic $189.
Fix: Define what is free (e.g. phone discussion, TO CONFIRM) or rename the step. (effort Low, Codebase/CMS). Check: Home copy states one consistent fee rule.

### [Medium] Few self-contained, specific answer passages
On service and city pages only 1-4 paragraphs reach 40 words; no tables; FAQ questions are accordion buttons, not headings; 9 city pages share a median 83% of sentences.
Fix: Add a direct answer under question-form H2/H3 on each service page with real specifics (process, permits, amperage, what the $189 covers) and unique local project detail per city page. (effort High, Codebase/CMS). Check: Each service page has at least one unique answer block; FAQ questions are h3.

### [Medium] Entity signals thin: no Person node, organization-authored undated posts
No Person or founder in prerendered JSON-LD; blog BlogPosting has Organization author and no datePublished; no visible date found.
Fix: Add Jason Walls as Person (founder) linked to #business, show a visible byline and true publish dates. (effort Low, Codebase/CMS). Check: JSON-LD has Person and datePublished.

### [Low] llms-full.txt has a mismatched Facebook URL and loose navigation labels
Facebook /fourwallselectric/ vs profile.php id; 'All Electrical Services' points to /electrical-repair/ only; 'Service Areas' points to the Glendale page only.
Fix: Correct or remove llms-full.txt entries. llms.txt files carry no Google ranking weight. (effort Low, Codebase/CMS). Check: Every URL in llms files matches sameAs and resolves to what its label says.

### [Low] Testimonials and 5.0 Google Rating cannot be checked from the page
Names labelled 'Google Reviews' / 'Verified Customer'; no link to the source profile; rating not verified in this audit.
Fix: Link to the Google review profile; confirm quotes are verbatim; do not add self-serving review markup. (effort Low, Codebase/CMS). Check: Testimonial section links to the source.

### [Low] Unknown and leftover URLs return 200
/about-3 surfaced in one search result and returns a 200 shell titled like the home page.
Fix: Return 404 or 301 for unknown paths. (effort Medium, Hosting/DNS). Check: curl -I /about-3 returns 404 or 301.

### [Info] Cookie banner heading precedes the H1
First heading in prerendered HTML is h2 'We Value Your Privacy'.
Fix: Use a non-heading element for the banner title. (effort Low, Codebase/CMS). Check: First heading is the H1.

### [Info] AI search crawlers are allowed; content is prerendered
robots.txt allows * and names GPTBot, ChatGPT-User, ClaudeBot, PerplexityBot and others; test requests with bot UA strings returned 200 with 27 KB on /ai-info/. No RSL licence (/license.xml 404).
Fix: Optionally name OAI-SearchBot and Claude-SearchBot (already covered by *). Blocking training bots is a business choice. (effort Low, Codebase/CMS). Check: robots.txt check.

## Top 5 changes
1. Reconcile address, hours and offers across Yelp, directories and Google; claim Yelp (Medium, Off-Site Accounts).
2. Remove the AI guidance section from /ai-info/ (Low, Codebase/CMS).
3. Resolve "Free Consultation" vs $189 and the unlabelled 8+ years tile (Low, Codebase/CMS).
4. Add unique answer blocks and real project evidence to Glendale, EV and panel pages (High, Codebase/CMS).
5. Build corroboration: Google profile, BBB, review requests, consistent bios (High, Off-Site Accounts).

## Limits
- Score is a heuristic checklist, not a predicted citation rate.
- Third-party pages were not opened: yelp.com, 602electric.com and buildzoom.com are outside this session's allowed network domains. Facts come from WebSearch snippet summaries.
- No paid visibility tool data; no platform numeric scores.
- Bot-UA tests from a sandbox IP do not prove how verified bots are treated by Cloudflare.
