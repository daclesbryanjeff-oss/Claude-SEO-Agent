# Agent readiness: fourwallselectric.com (2026-12-31)

Lighthouse Agentic Browsing (ESTIMATE, not run): mobile 2/3, desktop 3/3. Agent-UX heuristic: unavailable.

## Findings
### [High] Unknown URLs return 200, and a linked /service-areas/ page does not exist
/this-page-does-not-exist/ and /service-areas/ return 200 to every user agent tried; the rendered page shows H1 '404' with robots 'index, follow', canonical '/' and the homepage title. 21 rendered pages link to /service-areas/. Dotted paths (/zzz.txt, /zzz.json) return a real 404. Agents that trust status codes treat these as valid pages.
Fix: Publish a real /service-areas/ page (or repoint the links) and have unknown routes return HTTP 404 with noindex; if the builder cannot, raise it with GoHighLevel support.
Verify: curl -s -o /dev/null -w '%{http_code}' https://fourwallselectric.com/this-page-does-not-exist/ returns 404; /service-areas/ returns 200 with its own H1.

### [Medium] Lab layout shift on mobile is above 0.1, mostly from the cookie banner
Playwright Pixel 7 emulation: layout shift 0.117 on / (both runs), 0.147 on /contact/ (1 of 2 runs; 0.001 on the other), 0.111 on /electrical-repair/; desktop 0.004-0.007. The main shift source is the fixed bottom cookie banner moving 23px at about 1-1.7s. Fonts and third-party hosts are blocked in this sandbox, so this is indicative only; no field data.
Fix: Reserve the banner's final size before it shows, or animate it with transform only. Confirm with PageSpeed Insights first.
Verify: PSI mobile cumulative-layout-shift is 0.1 or lower.

### [Medium] Quote form is a third-party iframe and could not be tested
/ and /contact/ embed https://link.leadmastermedia.com/widget/form/3bdg5v3JsczAhBcGL5NP (iframe has a title). The host is blocked here, so field labels, submit behaviour, success/error states and consent fields are unverified. The site bundle (/assets/index-CdohBW5f.js) contains no form submission code, so there is no site-side response.ok check to review. The prerendered contact.raw.html contains no iframe tag.
Fix: Test the form manually with a keyboard and accessibility inspector: every field labelled, a visible persistent success and error message, consent checkboxes unchecked by default and recorded in the CRM.
Verify: A test submission arrives in the CRM with its consent values; DevTools accessibility tree shows a name for each field.

### [Low] Menu buttons do not expose expanded state
'Services', 'Service Areas' (desktop) and 'Toggle menu' (mobile) have no aria-expanded or aria-haspopup. Enter on 'Services' did reveal links, so the menu works by keyboard; an agent cannot read whether it is open.
Fix: Set aria-expanded (true/false) and aria-controls on the three toggle buttons.
Verify: aria-expanded changes when each button is activated.

### [Low] Browser-style requests receive an empty client-rendered shell
With Sec-Fetch-Dest: document the response is about 7.5 KB with an empty #root and a noscript summary (H1, two paragraphs, 11 links). curl, python-requests and Googlebot UAs got the 49 KB prerendered home. Agents that run JavaScript see the full page; a non-rendering fetcher that sends browser headers sees only the summary.
Fix: If the platform allows, serve the prerendered HTML to all requests.
Verify: curl with 'Sec-Fetch-Dest: document' returns the same main content as plain curl.

### [Info] Booking flow on Housecall Pro not verified
Booking links (book.housecallpro.com) are named real anchors opening in a new tab, and the URL is also in llms.txt. The host is blocked here, so the booking steps were not tested.
Fix: Complete a test booking manually, checking field labels, any CAPTCHA and the confirmation screen.
Verify: Manual booking reaches a clear confirmation.

### [Info] No Markdown delivery
.md URLs (/index.md, /about.md) return the 200 HTML shell, and Accept: text/markdown returns HTML with no Vary: Accept. An opportunity, not a defect.
Fix: Optional; do not add unless the platform supports it. The 404 fix should also cover .md URLs.
Verify: curl -H 'Accept: text/markdown' returns text/markdown.

### [Info] No Content-Signal in robots.txt
robots.txt allows all agents and states no Content-Signal preference. Content-Signal is a proposal (IETF individual draft expired 2026-04-04; checked 2026-09-23).
Fix: Only if the owner wants to state a policy: decide ai-train yes/no, then add the line inside every group, not only '*'.
Verify: Each robots.txt group contains the chosen Content-Signal.

### [Info] llms-full.txt has a claim to confirm
llms-full.txt states 'Google Business Profile: Verified Local Business Profile' and that real estate repairs come with 'certified completion invoices'. Neither was verified in this audit.
Fix: Owner to confirm both (TO CONFIRM) and remove any that cannot be supported.
Verify: Owner confirmation recorded.

### [Info] No ai-catalog.json, WebMCP or other agent discovery files
/.well-known/ai-catalog.json, security.txt, api-catalog, agent-card.json, mcp.json, ucp and OAuth metadata all return 404; no WebMCP registration found in the bundle or rendered DOM. These are drafts or proposals (checked 2026-09-23) and the site runs no API.
Fix: No action needed.
Verify: n/a

## What works
- robots.txt returns 200, explicitly allows training, search and user-triggered AI agents, and lists the sitemap
- llms.txt (H1, links) and llms-full.txt (6.4 KB) return 200 and are linked from the shell; facts seen match the site (phone, email, ROC #359404, hours, $189, 2-year warranty)
- No visible interactive element without a name on /, /contact/, /electrical-repair/ (desktop and mobile); no focusable content inside aria-hidden
- header, nav and main landmarks; named cookie dialog; FAQ buttons expose aria-expanded; phone numbers are tel: links
- Full prerendered HTML is served to non-browser fetchers
- /ai-info/: no AI-directed instructions or inline-hidden text found by pattern search
- Missing dotted paths return a real 404

## Notes
- Lighthouse 13.x Agentic Browsing was NOT run. Estimate from own checks: mobile 2/3, desktop 3/3 (accessibility tree estimated pass without axe; CLS fail mobile/pass desktop; llms-txt pass; ard-schema and WebMCP N/A). If lab CLS is under 0.1 in PSI, mobile would be 3/3.
- Agent-UX 0-100 heuristic unavailable: agent_ux_check.py and agentic_check.py cannot resolve DNS here.
- WAF treatment of agent user agents not tested (no authorization; only generic UAs compared). Edge is Cloudflare; review its logs and AI bot settings.
- Access policy - training: GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot, Bytespider allowed.
- Access policy - search: Googlebot, Bingbot, PerplexityBot, Applebot allowed; OAI-SearchBot and Claude-SearchBot fall under '*' (allowed).
- Access policy - user-triggered: ChatGPT-User allowed; Claude-User and Perplexity-User fall under '*' (allowed).
- Standards: WebMCP (Chrome origin trial M149-M156), Content-Signal, ai-catalog.json/ARD and Web Bot Auth are drafts or proposals, checked 2026-09-23 (99 days old; refresh advised).
- No llms.txt or robots.txt change is required, so no fix file was written.
