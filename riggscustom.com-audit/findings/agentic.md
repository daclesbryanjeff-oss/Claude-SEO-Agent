# Agent readiness: riggscustom.com (2026-12-29)

Lighthouse Agentic Browsing: not available. Agent-UX heuristic: unavailable. Score: none.

## What works
- Content is present in server HTML.
- header, nav, main and footer on every saved page; one H1 per page.
- All text inputs have labels; all 8 checkboxes are named in the accessibility tree; submit button reads 'Get My Free Estimate'.
- Header and footer phone links are tel: links with the number as text.
- robots.txt allows all agents; llms.txt and .json probes return real 404s.

## Findings

### [P0] Mobile menu button and floating call button have no accessible name (High, effort Low, Codebase/CMS)
Live Chromium accessibility tree at 390px (/contact) shows an unnamed 'button' (lg:hidden hamburger, icon only) and an unnamed 'link' to tel:4804636651 (fixed bottom-right). Saved HTML of every page has the same 2 unnamed controls. An agent using the tree cannot tell which opens navigation or places a call.
- Fix: Add aria-label='Open menu' plus aria-expanded to the button, and aria-label='Call (480) 463-6651' to the floating link; mark their SVGs aria-hidden.
- Verify: ariaSnapshot at 390px shows both names.

### [P1] Header email link shows info@ but opens a Gmail address (High, effort Low, Codebase/CMS)
The header link text is info@riggscustom.com, its href is mailto:riggscustomrenovations@gmail.com (saved HTML and live tree). The footer link uses mailto:info@riggscustom.com. An agent asked to email the business gets two different recipients.
- Fix: Confirm the monitored inbox (TO CONFIRM) and make text and href match everywhere.
- Verify: Every mailto href equals its visible text.

### [P1] SMS consent choice is not included in the form submission (High, effort Low, Codebase/CMS)
In /assets/index-C_u-luQ2.js the contact submit handler builds its payload (name, email, phone, city, services, message, tags, locationId) without sms_consent; the checkbox only sets local component state, and the external-tracking call omits it too. A person or agent cannot have the choice recorded from this request. Static code reading; the receiving GoHighLevel workflow was not inspected.
- Fix: Send the consent value and timestamp with the lead, and check how the CRM currently sets SMS permission.
- Verify: Submit a test lead (owner only) and confirm the consent field arrives.

### [P1] Form can report success when the endpoint rejects the lead (Medium, effort Low, Codebase/CMS)
The handler awaits fetch() to services.leadconnectorhq.com/hooks/.../contact-form but never checks response.ok, then navigates to /thank-you. Only a network or CORS error reaches the 'Something went wrong' toast, so an HTTP 4xx/5xx that returns CORS headers looks like success. Not exercised: no form was submitted.
- Fix: Treat non-2xx as failure and keep a persistent inline error; verify the /thank-you confirmation manually.
- Verify: Simulate a 500 response and confirm an error state.

### [P1] Unknown URLs return HTTP 200 (soft 404) (Medium, effort Medium, Hosting/DNS)
/zz-no-such-page-7f3a, /zz/deep/x, /about.md and /index.md return 200 text/html, 2887 bytes: the empty app shell with homepage title and canonical. Paths with .txt/.json return a real 404 (8619 bytes).
- Fix: Serve status 404 for unknown extensionless routes, keeping /thank-you and other real client routes working.
- Verify: curl -I a random path returns 404.

### [P2] Service and SMS checkboxes are 16x16 px (Low, effort Low, Codebase/CMS)
8 checkboxes on /contact measure 16x16 at 1366px and 390px (below the 24x24 WCAG 2.2 AA size). They are named and have clickable labels, which mitigates this. The at-least-one-service rule is enforced only in JavaScript via a toast, with no required state in the tree.
- Fix: Enlarge to 24px, group them in a fieldset with a legend stating 'choose at least one', and add autocomplete tokens (given-name, family-name, email, tel, address-level2).
- Verify: Box size and tree show group and requirement.

### [P2] Heading levels skip (Low, effort Low, Codebase/CMS)
Saved HTML: skips h1 to h3 and h2 to h4 on most templates (contact: h1,h3,h2,h4...). Small eyebrow labels are marked h3 before the section h2 (home: 'Meet The Owner' h3 then 'Tanner Riggs' h2).
- Fix: Make eyebrow labels non-heading text and use h2 then h3 in order.
- Verify: No level jumps greater than one.

### [P2] No robots.txt policy specific to AI agents and no Content-Signal (Info, effort Low, Hosting/DNS)
robots.txt (160 bytes, 200) has Googlebot, Bingbot, Twitterbot, facebookexternalhit and * groups, all Allow: /. No AI tokens, Content-Signal or Sitemap line. Everything is allowed, so this is an unstated preference, not a block.
- Fix: Owner decides the training preference; if wanted, add Content-Signal inside each group (policy/draft, checked 2026-09-23) and a Sitemap line.
- Verify: curl /robots.txt.

### [P2] llms.txt absent (Info, effort Low, Codebase/CMS)
/llms.txt and /llms-full.txt return 404. Opportunity only; no ranking or citation effect is claimed.
- Fix: Optionally publish an H1, summary and links to services, areas and contact, using verified facts only.
- Verify: /llms.txt returns 200 text/markdown or text/plain.

### [P3] Markdown delivery, ai-catalog.json, /.well-known files and WebMCP not present (Info, effort Medium, Codebase/CMS)
Accept: text/markdown returns text/html; no Vary: Accept. ai-catalog.json, agent-card.json, agent.json, api-catalog, mcp.json, mcp/server-card.json, ucp, security.txt and OAuth metadata all 404. No modelContext or toolname in saved HTML or the JS bundle. These are opportunities; the site exposes no agent resources that need a catalog. WebMCP and ai-catalog are drafts/proposals (checked 2026-09-23).
- Fix: No action needed now. A WebMCP estimate-request tool is a later option only after the P0/P1 form items, with human confirmation before sending.
- Verify: Re-probe the paths.

## Notes
- Offline agent-readiness checks passed: 5/10. PASS: server-rendered content; robots.txt reachable; form text fields and checkboxes named; header/nav/main/footer landmarks; native interactive elements (no div-click controls found). FAIL: AI-specific robots groups; real 404 for unknown URLs; link/button names; heading order; 24px target size. Optional items (llms.txt, Markdown, ai-catalog, WebMCP, Content-Signal) are not counted.
- Lighthouse Agentic Browsing: not available, no fraction reported. CLS not measured. agentic_check.py and agent_ux_check.py not run (sandbox has no local DNS); no Agent-UX 0-100 score. WAF/UA matrix not tested.
- Access: training (GPTBot, ClaudeBot, Google-Extended): allowed via *; search (OAI-SearchBot, Claude-SearchBot, PerplexityBot): allowed via *; user-triggered (ChatGPT-User, Claude-User, Perplexity-User, Google-Agent): allowed via *, and some of these may not follow robots.txt. robots.txt only; Cloudflare treatment of agents untested.
- LeadConnector: widgets.leadconnectorhq.com (chat) was blocked in this sandbox, so the chat widget's accessibility was not tested. The estimate form is first-party React posting to services.leadconnectorhq.com, so it renders without the widget but depends on JavaScript (no action attribute). Server HTML of /contact contains a static snapshot of chat widget markup.
- Related (other category): most non-home pages canonicalise to the homepage (see AUDIT-CONTEXT), which can mislead agents that follow canonicals.
- Live tree checks used Playwright with its default launch (Chromium sandbox off by default) in this cloud sandbox.
