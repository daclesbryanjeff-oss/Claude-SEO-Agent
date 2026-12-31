# SXO findings: fourwallselectric.com (2026-12-31)
**SXO Gap Score: 60/100** (separate from SEO Health Score)

## Page-type verdict
No page-type mismatch: all four queries reward contractor service/city pages, which the site has. The gaps are decision content, proof, consistency and one dead URL.

## SERP intent
| Query | Observed result types | Target | Mismatch | Note |
|---|---|---|---|---|
| electrician Glendale AZ | contractor home/city pages (9/10), 1 directory | /electrician-glendale-az/ and / | ALIGNED (duplicate targeting: MEDIUM) | Own site not in returned list |
| electrical panel upgrade Glendale AZ | contractor service pages (10/10) | /electrical-panel-upgrades/ | ALIGNED | Own page returned, plus the dead /panel-upgrades |
| EV charger installation Glendale AZ | contractor service pages (10/10) | /ev-charger-installation/ | ALIGNED | Own site not in returned list |
| electrician Peoria AZ | contractor home/city pages (9/9) | /electrician-peoria-az/ | ALIGNED (weak local proof) | Own site not in returned list |

## SERP Features & Question Signals
| Feature | Observation |
|---|---|
| AI Overview | Not observable |
| Featured snippet | Not observable |
| People Also Ask | Question-mining fallback (live Google PAA box hidden in WebSearch): panel cost? permit? APS/SRP? does EV need panel upgrade? rebates? who can do BINSR repairs? same-day fee? |
| Video/Image packs | Not observable |
| Local Pack | Not observable; local intent inferred from all-contractor results |
| Discussions/Forums | None in the 4 core result lists; a BiggerPockets thread appeared in the BINSR mining search |
| Related searches | Not observable |

Sources seen: mistersparky.com, expressairandelectric.com, orangegatorelectric.com, domecoelectric.com, javielectric.com, expertise.com (Glendale); cbrothers.com, resarizona.com, sunvalleyelectricalllc.com, phxazelectrician.com (panel); connectelectricsolutions.com, jenoselectricllc.com, drvoltelectric.com (EV); templeelectricinc.com, myazelectrician.com, acdesertelectric.com (Peoria).

## User stories
- **Urgent repair homeowner (decision)**: I want to restore power or stop a tripping breaker today, because it feels unsafe, but I'm blocked because I can't tell if anyone will come today or what it costs. (Signal: emergency query results cite dispatch fees and 24/7 claims; Peoria results advertise 24/7 / same-day)
- **Planned panel upgrade homeowner (consideration)**: I want to know whether I need 200A and what it costs, because it is a large purchase, but I'm blocked because no local price range, permit or utility detail. (Signal: panel SERP and question-mining summaries lead with $ ranges, permits, FPE/Zinsco)
- **New EV owner (consideration)**: I want to add Level 2 charging without an unnecessary panel swap, because fear of paying for more than needed, but I'm blocked because unclear capacity answer and utility rebates. (Signal: question-mining fallback: panel needed?, APS/SRP rebates, load management)
- **Seller or agent under BINSR deadline (decision)**: I want to get inspection items fixed and documented before close, because the deal can fall through, but I'm blocked because no turnaround or paperwork promise. (Signal: question-mining fallback: AAR article on licensed contractor for BINSR repairs)
- **Homeowner vetting electricians (awareness to consideration)**: I want to compare licensed local firms, because worry about being upsold or unlicensed work, but I'm blocked because no review count or job evidence. (Signal: SERP summaries urge ROC verification and review comparison; directory result (expertise.com))

## Persona scores (weakest first; 25 points each)
| Persona | Pages | Relevance | Clarity | Trust | Action | Total | Top gap |
|---|---|---|---|---|---|---|---|
| Realtor / home seller | /real-estate-electrical-repairs/ | 16 | 13 | 13 | 12 | 54 | No BINSR, deadline, documentation or report-upload path |
| Planned upgrade homeowner | /electrical-panel-upgrades/ + /ev-charger-installation/ | 17 | 11 | 15 | 15 | 58 | No price range, permit or APS/SRP answer in own copy; 'free quote' vs $189 |
| Urgent repair homeowner | /same-day-electrical-service/ + /electrical-repair/ | 22 | 19 | 15 | 17 | 73 | Timing is 'today' in the H1 but 'based on availability' below; no after-hours policy; cookie banner covers hero CTAs |

Systemic: Clarity and Trust suffer from template copy (no price/process specifics, same testimonials everywhere).

## Gap analysis
| Page | page_type/15 | content_depth/15 | ux/15 | schema/15 | media/15 | authority/15 | freshness/10 | Total |
|---|---|---|---|---|---|---|---|---|
| /electrician-glendale-az/ | 13 | 7 | 10 | 11 | 7 | 9 | 5 | 62 |
| /electrical-panel-upgrades/ | 14 | 7 | 10 | 11 | 6 | 9 | 5 | 62 |
| /ev-charger-installation/ | 14 | 7 | 10 | 11 | 5 | 8 | 5 | 60 |
| /electrician-peoria-az/ | 12 | 5 | 10 | 11 | 5 | 7 | 5 | 55 |

Evidence: type matches SERP; depth about 2,100-2,300 main words but largely shared template; UX has hero CTAs, offset by the cookie overlay; schema has Electrician + Service/Breadcrumb (no street address); media is mostly shared service-card imagery; authority is ROC/warranty without review count or job proof; freshness is sitemap lastmod 2026-09-17 only.

## Findings
### [High] Old URL /panel-upgrades surfaces in search results but renders a 404
WebSearch for 'electrical panel upgrade Glendale AZ' listed https://fourwallselectric.com/panel-upgrades (title 'Trusted Electrician in Glendale, AZ') alongside the live /electrical-panel-upgrades/. Live check: Googlebot UA gets HTTP 200, 7.5 KB, homepage title, robots 'index, follow', canonical '/'; Playwright renders H1 '404' with no phone link (same as /zzz-nope). The URL is not in the sitemap. Whether Google itself indexes it was not verified.
- Fix (Low, Hosting/DNS): 301 /panel-upgrades (and /panel-upgrades/) to /electrical-panel-upgrades/; make unknown URLs return a real 404. Check Search Console for other legacy URLs.
- Verify: curl -I -A Googlebot https://fourwallselectric.com/panel-upgrades returns 301 to /electrical-panel-upgrades/

### [High] Service pages lack the local panel/EV decision content searchers need
Page type matches the SERP, depth does not. Panel and EV pages: no price range (only the $189 diagnostic), no SRP mention, no panel brands (Zinsco/Federal Pacific); APS and permit handling appear only inside customer testimonials, not in the business's own copy. Cost FAQ answers 'depends on scope'. SERP/question-mining results lead with cost ranges, permits, APS/SRP, and whether an EV charger needs a panel upgrade.
- Fix (Medium, Codebase/CMS): Add to each page, in own copy: what drives cost and a price range (TO CONFIRM by owner), City of Glendale permit and inspection steps, APS/SRP disconnect coordination (TO CONFIRM), signs/brands that warrant replacement, typical job duration (TO CONFIRM), and for EV a load-calculation / load-management explanation.
- Verify: Panel and EV pages contain permit and APS/SRP sections outside the testimonial block

### [High] Realtor/seller page does not speak the Arizona transaction language
/real-estate-electrical-repairs/ has no BINSR mention, no response-time or closing-deadline statement, no written estimate/invoice or re-inspection documentation offer, and no agent-specific CTA. CTAs are the generic 'GET A FREE QUOTE' and 'Call'.
- Fix (Medium, Codebase/CMS): Add 'BINSR electrical repairs' section: send report, itemised written quote within a stated time, completion before close, invoice listing ROC #359404 for the BINSR file (all timings TO CONFIRM). CTA 'Send us your inspection report' with an upload/email path.
- Verify: Page mentions BINSR and has a report-submission CTA

### [High] 'Free quote' / 'Free Consultation' conflicts with the $189 diagnostic fee
Hero and closing CTA on service and city pages say 'GET A FREE QUOTE'; home process step 1 is 'Free Consultation'; cost FAQs say work must be evaluated before pricing and the Service Call & Diagnostic is $189. A visitor cannot tell what is free.
- Fix (Low, Codebase/CMS): State the rule next to the CTA, e.g. which project quotes are free and when $189 applies (TO CONFIRM with owner), or rename the CTA.
- Verify: Each page with 'free' also states what is and is not free

### [Medium] Same-day page headline promises more than the body
/same-day-electrical-service/ H1 'Electrical Problem? We Fix It Today.' while the H2 and FAQ say 'Same-Day or Next-Day ... availability may depend on scheduling'. Hours are Mon-Fri 7-5, weekends closed (contact page); the urgent page was not observed stating after-hours policy.
- Fix (Low, Codebase/CMS): Change H1 to 'Same-Day or Next-Day Electrical Repair in Glendale'; state call-by cutoff and weekend/after-hours policy (TO CONFIRM), plus a safety line (burning smell or sparking: call 911 / utility).
- Verify: H1 matches FAQ; hours and after-hours policy visible above the fold

### [Medium] Home and /electrician-glendale-az/ target the same head term
Home title 'Trusted Electrician in Glendale, AZ'; city page 'Electrician in Glendale, AZ'; a blog post /blog/trusted-electrician-glendale-az/ also targets it. About 6 of the 10 results for 'electrician Glendale AZ' were root/home URLs, about 3 city subpages, 1 directory. Cannibalisation is a risk, not measured (no Search Console).
- Fix (Medium, Codebase/CMS): Make the home page the owner of 'electrician Glendale AZ'; differentiate or consolidate (301) the Glendale city page and blog post after checking Search Console query-to-page data.
- Verify: Search Console shows one URL receiving the Glendale head-term impressions

### [Medium] Peoria (and other city) pages have no city-specific proof
/electrician-peoria-az/ is a template: city name swapped, no Peoria job, photo story, neighbourhood or permit note. City pages share a median 83% of sentences (audit context). Peoria results are led by firms listing Peoria street addresses (Temple Electric, A.C. Desert, My AZ Electrician, Sparkline), which a Glendale service-area business cannot match on proximity.
- Fix (Medium, Codebase/CMS): Add real Peoria job examples, photos, neighbourhoods, permit process and Peoria-tagged reviews (only genuine ones). Do not invent an address.
- Verify: Peoria main content has unique sections not present on other city pages

### [Medium] Cookie banner covers hero CTAs on first mobile view
Playwright 390x844 on the Glendale and panel pages: the consent dialog hides both hero buttons and most of the fixed bottom call bar. Urgent visitors must dismiss it first.
- Fix (Low, Codebase/CMS): Use a slim bottom strip that sits above the call bar, or delay it; keep the call button uncovered.
- Verify: 390px screenshot shows a tappable Call button with the banner open

### [Medium] Proof is generic: no job-level photos or reviews by service
Same testimonial block reused across pages; '5.0 Google Rating' shown with no review count or link observed in page text; /our-work/ has 28 words of main text and 25 images with no job descriptions.
- Fix (Medium, Codebase/CMS): Match reviews to service (the APS-coordination and permit quotes belong on the panel page), link to the Google profile with a real count (TO CONFIRM), and caption project photos with scope and city.
- Verify: Service pages show service-relevant reviews and captioned project photos

## Limitations and notes
- SXO Gap Score is separate from the SEO Health Score. It is the mean of four target pages (analyst judgement, not a measured metric): /electrician-glendale-az/ 62, /electrical-panel-upgrades/ 62, /ev-charger-installation/ 60, /electrician-peoria-az/ 55.
- SERP data comes from the US WebSearch tool, not geolocated Google: rank order, local pack, AI Overview, PAA and ads were not observable. Page types were inferred from titles and URLs; competitor pages could not be fetched (hosts blocked, e.g. www.mistersparky.com, phxazelectrician.com), so competitor depth, schema and media were not compared.
- No Search Console, analytics or ranking data; 'why it fails to rank' cannot be attributed to these gaps alone. Off-page factors (Google Business Profile, reviews, citations, links) were not assessed.
- Price, rebate and tax-credit figures in search summaries are unverified and must not be copied to the site.
- Follow-ups: seo-local (GBP), seo-content (E-E-A-T), seo-schema.
