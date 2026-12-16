# Re-audit delta - prestigeazcarpentry.com (2026-12-16, after GoHighLevel fixes)

Fresh crawl of 27 URLs (23 sitemap URLs + /, /home, /Renovation, /HomeAdditions), 0 errors. Previous audit archived in `previous-audit/` (score 50).

## Fixed
| Item | Before | Now |
|---|---|---|
| Canonicals | 22 -> /contact, 2 -> /about, loop | Self-referencing on 25/27 URLs |
| Call Now tel: link | dialled (520) 445-5824 | tel:+15206755151 on every page |
| /contact mailto | albert@prestigecarpentry.com | albert@prestigeazcarpentry.com |
| robots.txt | 0 bytes | Allow all + Sitemap line |
| sitemap.xml | missing | 23 URLs, lowercase, no duplicates |
| llms.txt | 0 bytes | 1,981 bytes, confirmed NAP |
| /thankyou | indexable | noindex, nofollow |
| JSON-LD phone/email | mixed, second number | +1-520-675-5151, correct email |

## Still open / new
- Homepage canonical -> /home (both / and /home); sitemap lists root. High.
- /renovation and /Renovation canonical -> /Renovation; sitemap lists /renovation. Medium.
- Google site: and brand searches still return only app.gohighlevel.com/v2/preview/* (19 URLs), some with old phone. Critical (time + GSC + GHL support).
- NEW: AggregateRating (5, 3 reviews) on 19/27 URLs, Review on 25/27; includes 'Do It All Contracting' testimonial. High.
- ROC 262618 (hero, footer) vs 362618 (stats, FAQ, city pages, schema) - unchanged.
- 20+ vs 30+ years - unchanged. 'Do It All Contracting' testimonial - unchanged.
- H1: 3 on / and /contact, 0 on /sahuarita - unchanged.
- No security headers; 404 meta-refresh to www - unchanged.
- tel: hrefs with spaces ('tel:+1 520-675-5151', 'tel:(520) 675 5151') - work on most phones, low.
- /thankyou title 'Tuscon' - low.
- Hero video 4,377,310 bytes, poster="" - unchanged. Second video 49,483,324 bytes (preload=metadata, placeholder poster).
