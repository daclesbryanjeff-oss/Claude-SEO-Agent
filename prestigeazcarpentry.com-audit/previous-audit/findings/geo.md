# GEO / AI Search Readiness - prestigeazcarpentry.com (tested 2026-12-16)

GEO Readiness (heuristic checklist, not a citation-rate prediction): **48/100**
Citability 60 (x25%) | Structural 60 (x20%) | Multi-modal 40 (x15%) | Authority/Brand 35 (x20%) | Technical access 40 (x20%)

## AI crawler access
- robots.txt: 200, 0 bytes -> no directives; all bots permitted by default (OAI-SearchBot, Claude-SearchBot, PerplexityBot, GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot all unrestricted). Not a block, but no explicit policy and no Sitemap line.
- Live curl of `/` with UAs GPTBot, ClaudeBot, PerplexityBot, OAI-SearchBot, Claude-SearchBot: all HTTP/2 200, 758,205 bytes (identical to default). No Cloudflare challenge seen from this egress IP. Caveat: UA-only test; Cloudflare bot rules keyed on IP/ASN may differ for real crawlers.
- Server HTML is complete (SSR via GoHighLevel; headings/FAQ text present in raw HTML). Cache-control max-age=60. `__cf_bm` cookie set.
- llms.txt: 200, 0 bytes -> effectively missing (no Google ranking weight; low-cost optional).
- RSL 1.0: not present (no licence declared; optional).

## Citability
- Strong: FAQ page has question H2s with direct, self-contained answers (e.g. "What does a framing contractor do?", "Are you licensed...?", "What areas do you work in?") - good passage shape. Service/city pages open with a direct statement of service + area + licence.
- Weak: city pages (10) are near-identical templated copy with swapped town name (observed Tucson page; search summaries also flagged templating) -> low unique extractable facts per city. Almost no specific numbers: claims "30+ years", "ROC 362618", "34-unit multifamily" and "6,200 sq ft Catalina Foothills" are self-reported with no dates, client names or sources. FAQ lacks FAQPage JSON-LD (no JSON-LD on /FrequentlyAskedQuestions, /about, /OurProjects, /contact).
- Homepage has 3 H1s; /sahuarita has 0 H1; no `sameAs` in schema (0 occurrences).
- Owner (Albert Silvain) bio on /about is a good E-E-A-T asset but has no Person schema, photo alt/credentials, or dates.

## Search & Entity Grounding Check (WebSearch Proxy) - tested 2026-12-16, recheck 2027-01-15
Point-in-time; search/LLM answers vary by model, session and location. This is NOT a Live Assistant Visibility Snapshot (no paid scraper data).
Key observation: every appearance of Prestige content was on `app.gohighlevel.com/v2/preview/...` (GoHighLevel preview host), never on prestigeazcarpentry.com. `site:prestigeazcarpentry.com` returned zero pages from the real domain. The canonical bug (everything -> /contact) plus a publicly indexable duplicate preview host likely explain this; unverified cause. (Preview host noindex status could not be checked - host blocked.)
| # | query | type | appeared | domain_cited | sources |
|1| framing contractor Tucson AZ | category | Yes (preview host) | No | app.gohighlevel.com/v2/preview/cRHHykxyEtYO3a8ZYeWi + 5 other previews; BBB, Angi, HomeAdvisor, Thumbtack |
|2| custom home framing Tucson | use-case | Yes (preview) | No | app.gohighlevel.com/v2/preview/QbmlYuhgneHus9eI8o68 etc.; BBB, Thumbtack, Houzz |
|3| commercial framing contractor Southern Arizona | use-case | Yes (preview) | No | app.gohighlevel.com/v2/preview/dEZB0C4tWlsGAdxra9WJ, fEggzmdTHbtOsiYea4mV; BBB pages |
|4| Prestige Carpentry Tucson | brand | Yes (preview) | No | app.gohighlevel.com/v2/preview/aZbeohKHxsnXio0zM09u (About); no Facebook/GBP/BBB/Angi listing surfaced |
|5| Prestige Carpentry ROC 362618 | brand | Yes (preview) | No | previews only; no roc.az.gov record surfaced; unrelated Prestige Carpentry LLC (Dallas TX Thumbtack) and UK firms surfaced |
|6| framing contractor Green Valley AZ | category | Yes (preview) | No | app.gohighlevel.com/v2/preview/OvsRLnHEcEDhWMyjiR2i; Bayou Construction and Framing, Acra, BBB |
|7| site:prestigeazcarpentry.com | index check | previews only | No | zero pages on the real domain; unrelated AZ Carpentry (HomeAdvisor) listings |
factual_errors: answer text repeated site claims uncritically; one summary noted conflicting hours (weekday vs 24/7 on different previews) and phone (520) 445-5824 on previews vs (520) 675-5151 in schema. No third-party errors found.

## Off-Site Entity Consistency Matrix
| platform | url | links_to_site | name_match | facts_status | notes |
|GBP|https://maps.app.goo.gl/SUv18etJPYNdkVje8 (linked from site)|not verified|unverified|unverified|short link cannot be resolved here; not surfaced in any search. TO CONFIRM name/phone/address/website field|
|Facebook|https://www.facebook.com/profile.php?id=61586205973539|unverified|unverified|unverified|numeric profile.php URL (new/unclaimed-style page, no vanity URL); not surfaced in search|
|AZ ROC|roc.az.gov lookup|n/a|unverified|unverified|licence 362618 appears only in the site's own pages; no official record found via search. TO CONFIRM licensee name, status, classification|
|BBB|-|-|-|not found|no Prestige Carpentry Tucson profile surfaced|
|Yelp|-|-|-|not found|none surfaced|
|Houzz|-|-|-|not found|none surfaced|
|Angi/HomeAdvisor|-|-|-|not found|only "AZ Carpentry" (different business) surfaced; do not attribute|
|Nextdoor|-|-|-|not checked|not indexable via search|
Name/NAP/owner: "Prestige Carpentry" (site/schema); owner Albert Silvain; address 2920 W Avenida de Las Flores, Tucson 85746 (schema only - not in visible footer text observed); phone conflicts.
fact_contradictions: (1) phone (520) 675-5151 [schema, header tel link] vs (520) 445-5824 [homepage tel link; also on preview Terms/Request pages]; (2) hours Mon-Fri 06:00-18:00 in schema vs "24/7" on at least one preview page; (3) testimonial names "Do It All Contracting" as the company that did a bathroom remodel while schema attributes review to Prestige Carpentry - WebSearch found no Do It All Contracting entity linked to Albert Silvain/Tucson (only unrelated CO/MA firms); relationship unknown, do not assert; (4) service area "Greater Phoenix Valley" vs Tucson-based; (5) legal entity form (LLC/sole prop) never stated.

## Platform readiness (qualitative; no paid-tool measurements)
- Google AIO/Search: poor until canonical bug fixed (all pages canonicalise to /contact).
- ChatGPT Search / Perplexity / Copilot / Claude: crawlable (200 to bot UAs) but entity content currently found on preview host, thin third-party corroboration, no brand mentions on review/directory sites.

## Top 5 changes
1. Fix rel=canonical to self-referencing on every page (Codebase/CMS, Low-Med).
2. Stop the GoHighLevel preview URLs competing: noindex/disable public preview, or 301/canonical to real domain; request reindex in GSC/Bing (Codebase/CMS + Hosting, Low-Med).
3. Claim/verify GBP, create BBB/Yelp/Houzz/Angi/Facebook vanity listings with identical NAP; add `sameAs` (Off-Site Accounts, Med).
4. Unify phone, hours; remove or explain "Do It All Contracting" testimonial; add FAQPage/Person/Organization schema and sitemap.xml (Codebase/CMS, Low).
5. Rewrite city pages with unique, verifiable facts (real projects, dates, permits jurisdictions) and add robots.txt with Sitemap + optional llms.txt content (Codebase/CMS, Med).
