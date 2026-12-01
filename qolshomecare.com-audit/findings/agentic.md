# Agent Readiness: qolshomecare.com (2026-12-01)

Method: bundled scripts unavailable (no DNS). Used curl via proxy and system Playwright (aria snapshot + DOM checks) on `/` and `/get-care-now/`. Lighthouse Agentic Browsing was NOT run.
Browser sandbox: Playwright launched with default settings; no sandbox warning observed.

## Agentic fraction (local approximation, NOT Lighthouse)
**6/11 local checks** = 6/6 usability checks pass + 0/5 optional discovery checks present. Lighthouse Agentic Browsing: not run (PSI not attempted). Agent-UX 0-100 heuristic: unavailable (agent_ux_check.py needs DNS); no score is given.

| Check | Result | Evidence |
|---|---|---|
| Server-rendered content | Pass | raw HTML has H1 and ~1509 words; rendered 1288 counted words (crawl) |
| Landmarks | Pass | header, 2 nav ("Main navigation"), main, aside, footer(contentinfo) |
| Form controls named | Pass | 11 controls (4 radios in labelled group, 4 inputs, 2 selects, 1 checkbox), all labelled; required marked; 1 named submit button |
| Links/buttons named, skip link | Pass | "Skip to content" -> #main; phone link `tel:` |
| Heading structure | Pass | 1 H1 per page (crawl) |
| robots.txt allows agents | Pass | `User-agent: *` / `Allow: /` / Sitemap; GPTBot and ClaudeBot UAs get 200 (CF not blocking) |
| Content-Signal | Absent (opportunity) | robots.txt has no Content-Signal; draft IETF proposal |
| /llms.txt, /llms-full.txt | Absent (opportunity) | 404 |
| Markdown (Accept: text/markdown) | Absent (opportunity) | returns text/html |
| /.well-known ai-catalog, api-catalog, mcp.json, agent-card.json, security.txt | Absent (opportunity) | all 404 (ai-catalog.json is a draft) |
| WebMCP | Absent (opportunity) | navigator.modelContext undefined; no toolname attributes (draft proposal) |

## Access policy lines
- Training crawlers: no explicit policy; allowed by `*` (GPTBot 200). Owner decision needed.
- Search crawlers: allowed by `*`.
- User-triggered agents: allowed; not blocked at robots or Cloudflare for tested UAs (UA spoof test only, not an agent matrix).

## Findings
1. Medium: Lead form posts cross-origin to FormSubmit with the owner's Gmail address exposed in HTML (`formsubmit.co/qolsaz@gmail.com`, no honeypot/captcha seen). Agents and scrapers can read the address and submit directly; spam and privacy risk, and an agent cannot verify a result besides redirect to `/request-received/`. Fix: use a server-side/serverless form endpoint or FormSubmit's token alias; add `_honey`. Effort Low-Med; Codebase. Verify: view-source shows no raw email.
2. Low: Header dropdowns are `<details class="nav-group">`; the accessibility snapshot shows only "group: About⌄" etc. without child links until expanded. Subpages remain reachable via homepage cards, footer and sitemap, so impact is small. Fix: optional; render sub-links as a visible list or ensure summary has a role/name. Effort Low; Codebase.
3. Low: Same full care form is embedded on homepage and /get-care-now/ (duplicate form, same field names); ZIP input lacks `autocomplete="postal-code"` (others have name/email/tel). Fix: add attribute. Effort Low.
4. Info/Opportunity: Add /llms.txt (draft in fixes/03-robots-or-llms.txt), consider a Content-Signal line in robots.txt after the owner decides on training use. Draft proposals; checked 2026-12-01 against local knowledge only (vendor-matrix.md not re-read). No ranking or citation effects promised.
5. Info/Opportunity: Markdown delivery, ai-catalog.json, WebMCP absent. Low value for a local service site; WebMCP for the care-inquiry form is optional and would need consent/PII review.

## What works
Server-rendered static HTML, clean semantics, labelled form, skip link, tel: links, robots open, 29 URLs in sitemap, JSON-LD present (Organization @graph).
