# Ready-to-Paste Fix Kit: qolshomecare.com (audit 2026-12-01)

Deploy in this order. Files marked "Confirm first" contain facts the owner must confirm,
or have properties deliberately left out until those facts are confirmed.

| # | File | Where it goes | Ready? |
|---|------|---------------|--------|
| 1 | `01-organization-schema.jsonld` | Inside `<script type="application/ld+json">` in the `<head>` of every page, replacing the current Organization graph | Confirm first |
| 2 | `02-page-schema.jsonld` | Template for service/specialty pages (example: companionship). Swap name/url/breadcrumb per page | Confirm first |
| 3 | `03-article-schema.jsonld` | Template for the 7 `/resources/` guides. Needs author + dates | Confirm first |
| 4 | `03-robots-or-llms.txt` | Optional `/llms.txt` at site root (no ranking effect promised). The Content-Signal robots line is optional | Confirm first |
| 5 | `04-titles-and-descriptions.csv` | Per-page `<title>` and `<meta name="description">` | Yes, except rows whose notes say TO CONFIRM |
| 6 | `05-copy-and-offsite.md` | On-page copy snippets + GBP / Caring.com / directory profile edits | Confirm first |

## Hosting / Cloudflare changes (no file needed)
1. Redirect rule: `www.qolshomecare.com/*` -> `https://qolshomecare.com/$1` (301), and `/index.html` -> `/` (301).
2. Cache rule for static assets (`*.webp, *.png, *.css, *.woff2`): `Cache-Control: public, max-age=31536000, immutable`
   (fingerprint `styles.css`, e.g. `styles.3f9a.css`, before enabling `immutable`).
3. Response headers: `Strict-Transport-Security: max-age=31536000; includeSubDomains`,
   `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`,
   `Content-Security-Policy-Report-Only: default-src 'self'; img-src 'self' data:; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; form-action https://formsubmit.co; frame-src https://www.google.com`
   (test in report-only mode first).

## Front-end changes
- Homepage hero: add `<link rel="preload" as="image" href="/care-at-home.webp" fetchpriority="high">`
  or render it as `<img fetchpriority="high">`. Remove `loading="lazy"` from the first content image on the 14 pages flagged.
- Convert the two owner headshots (1536px PNG, about 294 KB and 274 KB) to about 400px WebP.

## TO CONFIRM (owner must supply before publishing)
- Public location/address to present. The site says Sun City; a third-party registry lists 1814 S 114th Dr, Avondale AZ 85323.
- Street address / geo, if the business wants them shown (a service-area business may hide its address).
- Arizona licensing status and licence number, insurance and bonding. Do not claim these until confirmed.
- Google review rating and count. Show them on the page before any rating markup; never mark up ratings that aren't visible.
- `sameAs` profile URLs (GBP, Facebook, LinkedIn, Yelp, BBB, Caring.com) once claimed.
- Author/reviewer names and publish/updated dates for each resource guide.
- Whether the $37-$46/hr rate range is current.
- Business opening hours. Only the owner contact hours (Mon-Thu 8am-6pm) are stated on the site.

## Verify after deploy
```bash
curl -sI https://www.qolshomecare.com/ | grep -i -E '^(HTTP|location)'
```
```bash
curl -sI https://qolshomecare.com/styles.css | grep -i cache-control
```
- Schema: https://validator.schema.org/ and the Rich Results Test on `/`, one service page, and one guide.
- PageSpeed Insights mobile for `/`: LCP < 2.5 s.
