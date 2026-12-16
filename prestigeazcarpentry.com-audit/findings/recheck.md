# Re-audit 2 delta - prestigeazcarpentry.com (2026-12-16)

Fresh crawl of 27 URLs, 0 errors. Earlier versions: `previous-audit/` (score 50) and `previous-audit/recheck-1/` (score 60).

## Fixed in this round
| Item | Re-audit 1 | Now |
|---|---|---|
| Homepage canonical | /home | / (and /home -> /) |
| Renovation canonical | /Renovation | /renovation (both case variants) |
| AggregateRating / Review JSON-LD | 19 / 25 URLs | 0 / 0 |
| JSON-LD validity | parsed | 27/27 parse; FAQPage on 4; ROC 362618 only |
| H1 count | 3 on / and /contact, 0 on /sahuarita | exactly 1 on all 27 |
| Years claim | 20+ and 30+ | 30+ only |
| /thankyou title | 'Tuscon' | 'Tucson' |

## Still open
- Google site: search still returns only app.gohighlevel.com/v2/preview/* (some with (520) 445-5824). Live site has no 445-5824 anywhere.
- Homepage hero: one badge 'ROC 262618' remains beside a 'ROC 362618' badge.
- 'Do It All Contracting' testimonial visible on 25/27 pages.
- /home, /Renovation, /HomeAdditions still return 200 (canonicalised correctly; Low).
- Schema: mixed GeneralContractor (7) / HomeAndConstructionBusiness (17) types, fragment @id, flat areaServed strings, no BreadcrumbList.
- Unchanged and not re-measured: hero video 4.4 MB, gallery ~27 MB, templated city pages, security headers.

## Re-check 3 (2026-12-16, later)
Fresh crawl of 27 URLs. No visible content, canonical, title, heading or media changes. JSON-LD was edited on 3 pages and review markup came back:
- /ourservices and /sahuarita: Review nodes (incl. 'Do It All Contracting' text) re-added.
- /thankyou: AggregateRating (5, 3 reviews) + Review nodes re-added.
Still open: homepage 'ROC 262618' badge, 'Do It All Contracting' visible testimonial, 4.4 MB hero video (unchanged, 4,377,310 bytes), gallery originals.
Score unchanged at 68 (schema 68 -> 66 offset by rounding; overall 67.9).

## Re-check 4 (2026-12-16)
Homepage hero badge now ROC 362618: one licence number site-wide. Review markup still on /ourservices, /sahuarita, /thankyou. Do It All testimonial and 4.4 MB video unchanged. Score 68 -> 69 (Content 64->67, AI 60->62, Schema 68->66).

## Re-check 5 (2026-12-16)
Review markup removed from /ourservices, /sahuarita, /thankyou (0 of 27 URLs). Do It All Contracting removed from the testimonial on all pages. Video unchanged (4.4 MB). Score 69 -> 70 (Content 67->70, AI 62->65, Schema 66->68; weighted 70.01).

## Re-check 6 (2026-12-16)
No changes on any of the 27 URLs (titles, canonicals, headings, JSON-LD, images, video). No review markup; ROC 362618 only. Hero video still 4,377,310 bytes, poster empty. site: search still returns only app.gohighlevel.com preview pages. Score holds at 70.
