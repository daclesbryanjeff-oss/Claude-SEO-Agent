# Agentic Readiness (prestigeazcarpentry.com, 2026-12-16)

Agentic fraction: 2/7 local checks passed. This is a hand-run local approximation, NOT Lighthouse Agentic Browsing and not the Agent-UX 0-100 heuristic (neither could run: no DNS in sandbox). Score: null.

## Evidence
- /robots.txt: 200, 0 bytes. /llms.txt: 200, 0 bytes. /sitemap.xml: 404.
- Markdown (Accept: text/markdown on /): 200 text/html, no Markdown. 
- ai-catalog.json, .well-known mcp.json, mcp/server-card.json, api-catalog, agent-card.json, security.txt, oauth-protected-resource, http-message-signatures-directory: all 404.
- WebMCP: no navigator.modelContext in live page; no markup in corpus.
- Aria snapshot (Playwright, / and /contact): zero header/nav/main/footer landmarks; 3 H1s each; form fields labelled; cookie banner first; images without alt (4/20 home, 3/3 contact). Snapshots saved in scratchpad (aria*.txt).
- Server HTML (home.raw.html) contains H1 text, 10 labels, JSON-LD: readable without JS.

## Findings
1. High: conflicting contact data. tel href (520) 445-5824 vs text 675-5151; mailto albert@prestigecarpentry.com vs albert@prestigeazcarpentry.com; ROC 262618 (4x) vs 362618 (12x) on home.
2. Medium: empty robots.txt, no policy, no Sitemap line.
3. Medium: no landmarks.
4. Medium: 3 H1s (two from form block).
5. Low: weak control names (generated combobox name), missing alt, empty llms.txt.
6. Info/opportunity: Markdown, ai-catalog, WebMCP, well-known all absent (draft/proposal formats).

## Access policy
Training: undeclared. Search: undeclared. User-triggered agents: undeclared. All default-allow; Cloudflare bot rules untested.

## Limitations
GHL widget/backend hosts (backend/widgets.leadconnectorhq.com, challenges.cloudflare.com, GTM, cloudflareinsights) were blocked, so chat widget, bot-protection and submission were not exercised. Not a site defect.

## Fix
fixes/03-robots-or-llms.txt (robots.txt + llms.txt draft with TO CONFIRM markers).
