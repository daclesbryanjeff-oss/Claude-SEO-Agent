# Agentic Readiness (heuristic, offline; no Lighthouse run)

Lighthouse Agentic Browsing fraction: NOT AVAILABLE (PSI/render scripts blocked by sandbox DNS). Do not read the offline estimate below as a Lighthouse X/N.
Offline DOM heuristic (my own 9 checks, saved DOM, not Lighthouse): 6/9 pass. Agent-UX 0-100 score: unavailable (render_page.py cannot run). No live accessibility snapshot taken; checks used saved pages/home.html and home.raw.html.

| Check | Result |
|---|---|
| role=main landmark | pass (role="main" x1) |
| navigation landmarks | pass (3 nav / role=navigation) |
| header/footer (banner/contentinfo) landmarks | fail (no <header>/<footer>) |
| Link accessible names | fail: 13 gallery "Button" anchors (class caption-button, href="" , no text); icon links have aria-label ("phone","email","facebook","yelp") but generic |
| Form labels | n/a (0 forms, 0 inputs) |
| Heading order | home h1>h2>h3 ok; /carpet-cleaning and /floor-and-vent-cleaning have 2 H1 (fail) |
| Server-rendered content | pass (raw HTML has 6 tel:, 3 mailto:) |
| Tap-to-call/mailto | pass, but tel: formats inconsistent (tel:8016749509 vs tel:801-674-9509) |
| Booking without blocked widget | partial: "Book Online" appears in DOM; booking relies on Housecall Pro BookingWidget.js (api.housecallpro.com, blocked in render) so agent completion unverified |

## Access policy
- Training: allowed (Content-Signal ai-train=yes; Content-Signal is an IETF-draft proposal, status as of audit date 2026-12-21 unverified against vendor-matrix)
- Search: allowed (search=yes; no Disallow lines)
- User-triggered agents / ai-input: allowed (ai-input=yes; single "User-agent: *" group, no per-bot rules)
Note: ai-train=yes is a Duda default; owner should confirm intent.

## Discovery
- llms.txt present (1.3KB, Duda auto-generated; lists 5 pages with descriptions; no phone/area/services detail).
- Markdown delivery: none (Accept: text/markdown returns 200 text/html; /index.md, /carpet-cleaning.md 404). Opportunity, not defect.
- /.well-known/ai-plugin.json, /ai-catalog.json, /.well-known/ai-catalog.json, /.well-known/mcp.json, /.well-known/security.txt: all 404 (live curl). Opportunity (ai-catalog is a draft).
- WebMCP: none (no modelContext / toolname markup). Opportunity (draft).
- Homepage links /house-cleaning (404) as "Floor & Vent Cleaning": agents following it hit a dead end.

## Findings
See agentic.json.
