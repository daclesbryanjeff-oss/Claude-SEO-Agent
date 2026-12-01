# GEO / AI Search Readiness: qolshomecare.com (2026-12-01)

**GEO Readiness Score: 63/100** (heuristic checklist, not a citation-rate prediction). Citability 16/25, Structure 15/20, Multi-modal 5/15, Authority/Brand 9/20, Technical 18/20.

## AI crawler access
robots.txt: `User-agent: * Allow: /` + Sitemap. curl UA test against https://qolshomecare.com/ (server: cloudflare): GPTBot 200, ClaudeBot 200, PerplexityBot 200, OAI-SearchBot 200, Claude-SearchBot 200. UA-only test; IP-based bot rules not testable here.

| Bot | Governs | robots | Edge |
|---|---|---|---|
| OAI-SearchBot | ChatGPT Search | allowed (User-agent * Allow /) | 200 |
| GPTBot | OpenAI training only | allowed | 200 |
| Claude-SearchBot | Claude search | allowed | 200 |
| ClaudeBot | Anthropic training only | allowed | 200 |
| PerplexityBot | Perplexity search | allowed | 200 |
| Google-Extended | Gemini training/grounding (not Search/AIO) | allowed (no rule) | not tested |
| Applebot-Extended | Apple Intelligence training | allowed (no rule) | not tested |
| CCBot/cohere-ai | training | allowed (no rule) | not tested |

llms.txt: 404 (missing; no Google ranking weight).

## Citability
Strengths: short self-contained answers (FAQ cost answer 22 words; Sun City FAQ answer ~35 words naming the company), question H2s on location pages, consistent $37-$46/hr range. Weaknesses: resource guides are 310-410 words with generic H2s ('What to look for'); no dates/authors on resources; every page repeats an identical Organization graph; images lack alt (2 per page); no outside statistics with attribution beyond outbound links to alz.org, NIA, DES.

## Search & Entity Grounding Check (WebSearch Proxy)
Tested 2026-12-01; recheck 2026-12-31. Point-in-time check using WebSearch only (not real assistant outputs). LLM and search answers vary by model, session, and location; results will differ on recheck.

| Query | Type | Appeared | Domain cited | Sources cited | Factual errors |
|---|---|---|---|---|---|
| home care Sun City AZ | category/commercial | No | No | homeinstead.com; caring.com; care.com; aplaceformom.com; bbb.org; comforcare.com; comfortkeepers.com; caringseniorservice.com | none observed (n/a) |
| in-home senior care Surprise AZ | category/commercial | No | No | homeinstead.com; care.com; caring.com; comforcare.com; amadaseniorcare.com | none observed (n/a) |
| Quality Of Life Specialists home care Sun City Arizona | brand | No (brand not found on own domain) | No | caring.com (Quality Of Life Specialists of Maricopa County, AZ, Avondale listing, 0 reviews, phone (800) 558-0653); homeinstead.com; comforcare.com | Answer said no Sun City listing found; third-party listing places business in Avondale |
| QOLS Home Care reviews | brand | No | No | homecare.co.uk; trustpilot.com; caring.com (other businesses); indeed.com | Returned unrelated agencies; brand 'QOLS Home Care' not resolved |
| "Quality of Life Specialists" Sun City AZ 623-806-0751 | brand/NAP | No (domain) | No | caring.com listing; newbizbot.ai NPI registry page (1814 S 114th Dr, Avondale AZ 85323; Kim Lewis owner/COO per result summary) | Phone matched an NPI registry record at an Avondale address, not Sun City; site shows no street address |
| non-medical home care West Valley Arizona cost | use-case | No | No | amadaseniorcare.com; homewatchcaregivers.com; caring.com; care.com; careyaya.org; homeinstead.com | none observed (n/a); site's $37-$46/hr range is not surfaced |

Result: qolshomecare.com appeared in 0/6. The only brand-name hits were third-party listings (Caring.com, NPI mirror, BBB category page).

## Off-Site Entity Consistency Matrix

| Platform | URL | Links to site | Name match | Facts | Notes |
|---|---|---|---|---|---|
| Website JSON-LD | https://qolshomecare.com/ | True | Quality Of Life Specialists, LLC (brand QOLS Home Care) | phone +1-623-806-0751, foundingDate 2012-07, founders Colleen Sbarboro-Lewis and Kim Lewis; no address, no sameAs | Avondale listed first in homepage location chips; H1/title say Sun City |
| Caring.com | https://www.caring.com/senior-care/arizona/avondale/quality-of-life-specialists-of-maricopa-county-az | unverified (page not fetchable; host blocked) | Variant: Quality Of Life Specialists of Maricopa County, AZ | Avondale location; phone (800) 558-0653 per search snippet (differs from site); 0 reviews | Via WebSearch summary only; claim/verify listing |
| NPI registry mirror (newbizbot.ai) | https://newbizbot.ai/npi/provider/1356198550 | unverified | Quality of Life Specialists, LLC | Phone 623-806-0751 matches; address 1814 S 114th Dr, Avondale AZ 85323; Kim Lewis owner/COO (per WebSearch summary) | Site says no customer-facing office; registered address is residential-looking, TO CONFIRM whether publishable |
| BBB | https://bbb.org/us/az/avondale/category/home-care | unverified | Quality Of Life Specialists (listed in Avondale category page per WebSearch) | not verified | Direct profile not fetched |
| Google Business Profile | https://g.page/r/CcY5fCz8-cIFEBM/review | unverified | unverified | Review short-link is linked from site; GBP content not inspected | Check name, category, service area, phone, website, hours |
| Yelp | n/a | None | None | not found in searches | Not verified |
| Care.com | n/a | None | None | not found for brand in searches | Not verified |
| Facebook / LinkedIn | n/a | None | None | not found; not linked from site | Site JSON-LD has no sameAs; no social links in external_links |
| AZ licensing (ADHS) | n/a | None | None | not verified | TO CONFIRM whether ADHS license/AHCCCS registration applies to this non-medical service; do not state any license on site until confirmed |

fact_contradictions:
- Site (title/H1) positions business in Sun City; third-party registry/listing data place it in Avondale; site states no customer-facing office and publishes no address.
- Name variants: 'Quality Of Life Specialists, LLC', 'QOLS Home Care', 'QOLS', 'Quality Of Life Specialists of Maricopa County, AZ' (Caring.com).
- Caring.com snippet phone (800) 558-0653 differs from site phone 623-806-0751 (may be tracking number; TO CONFIRM).
- Cost: site cites $37-$46/hr; no off-site profile surfaced showing pricing (not a contradiction, a gap).


Platform readiness (qualitative): Google AIO/Bing: crawlable, thin local entity. ChatGPT/Perplexity: bots permitted, not surfaced. No numeric scores (no paid tool data).

## Findings

### [High] Brand has no off-site entity footprint linked from the site; no sameAs
Organization JSON-LD has no sameAs; no social/directory links in external_links except a g.page review short-link. Brand queries ('QOLS Home Care reviews', 'Quality Of Life Specialists Sun City') did not return qolshomecare.com.
- Fix: Claim/verify GBP, Caring.com, BBB, Facebook, LinkedIn with identical name/phone/service area and site URL; then add real URLs to sameAs.
- Effort: Medium | Surface: Off-Site Accounts | Verify: Search brand name + 'Sun City AZ'; site domain appears; sameAs URLs return 200 and link back.

### [High] Location/NAP ambiguity (Sun City vs Avondale, name variants)
See fact_contradictions. Site publishes no address; registry data shows Avondale.
- Fix: Decide canonical name ('Quality Of Life Specialists, LLC' dba 'QOLS Home Care') and service-area presentation; state once on About and in schema (areaServed already present); align GBP as service-area business.
- Effort: Low | Surface: Codebase/CMS | Verify: Same name/phone/area text on site, GBP, Caring.com, BBB.

### [Medium] Not surfaced for any tested category/use-case query
0 of 6 WebSearch proxy queries returned qolshomecare.com; results dominated by Home Instead, Caring.com, Care.com, Amada, ComForCare.
- Fix: Build local entity and third-party citations first; keep question-led location pages; add citable cost passage with dated source.
- Effort: High | Surface: Off-Site Accounts | Verify: Recheck same queries on 2026-12-31 and monthly.

### [Medium] Strong, citable cost and FAQ content is under-structured
Cost range ($37-$46/hr) appears in FAQ and cost page as short self-contained answers (22-23 words) but no FAQPage schema or dated 'last reviewed' line; 29 pages all carry the same Organization graph with no page-specific types. Several resource pages are ~310-370 words.
- Fix: Add last-reviewed dates and author (Kim/Colleen) bylines on resources; add FAQPage markup only where visible Q&A exists (rich-result eligibility is limited, but it clarifies structure); expand direct answers to 40-60 words under each question H2.
- Effort: Medium | Surface: Codebase/CMS | Verify: Each resource has visible date + author; schema validates.

### [Medium] Credentials and trust proof not machine-readable
Team bios claim 25-30 years healthcare, Mayo Clinic/Abrazo West, 150+ CNAs trained; no licensing, insurance/bonding or background-check statement found; no Person schema jobTitle/sameAs beyond names; no images with alt (2 per page without alt).
- Fix: Add Person schema with jobTitle and a LinkedIn sameAs once confirmed; state licensing/insurance facts only after confirmation (TO CONFIRM).
- Effort: Low | Surface: Codebase/CMS | Verify: Person nodes carry jobTitle/sameAs; claims match LinkedIn.

### [Low] llms.txt missing
/llms.txt returns 404 (verified 2026-12-01). No Google Search ranking weight; optional convenience file.
- Fix: Optional: add short factual llms.txt listing key pages; no instructions to AI systems.
- Effort: Low | Surface: Codebase/CMS | Verify: curl returns 200 text/plain.

### [Info] Cloudflare edge allows AI user agents
curl with UA GPTBot, ClaudeBot, PerplexityBot, OAI-SearchBot, Claude-SearchBot all returned HTTP 200 on / (server: cloudflare). UA-only test; does not prove no IP/ASN-based bot management for real crawlers. robots.txt is allow-all with Sitemap.
- Fix: Keep AI crawl control off for search bots; periodically recheck Cloudflare Bot Fight/AI Audit settings.
- Effort: Low | Surface: Hosting/DNS | Verify: Repeat curl UA test after any Cloudflare change.


## Limits
Third-party hosts (caring.com, newbizbot.ai) blocked for direct fetch; off-site data is from WebSearch summaries. Offer: Generate a PDF report with `/seo google report`.