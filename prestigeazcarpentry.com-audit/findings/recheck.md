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
