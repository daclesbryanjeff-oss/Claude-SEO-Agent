# Four Walls Electric – Fix Kit

Nothing here is ready to paste until every TO CONFIRM item below is answered by the owner.

## Files

| File | What it is | Where it goes |
|---|---|---|
| 01-organization-schema.jsonld | One merged business entity (Electrician) + WebSite | Site-wide head (replaces the Electrician + Organization nodes) |
| 02-page-schema.jsonld | Town page WebPage + Service + corrected BreadcrumbList (Peoria example) | Each town page head |
| 03-about-page-schema.jsonld | About page AboutPage + Person (Jason Walls) | /about/ head |
| 04-titles-and-descriptions.csv | Title and meta description rewrites (15 rows) | Page SEO settings |
| 05-copy-and-offsite.md | Copy fixes, /ai-info/ clean-up, directory corrections | Site copy + GBP/directories |

## Deployment order

1. Fix /service-areas/ first (create the page or change the 21 links and the town breadcrumbs).
2. Replace the Electrician and Organization JSON-LD on every page with 01-organization-schema.jsonld (one copy per page head).
3. Replace each town page's BreadcrumbList with the pattern in 02-page-schema.jsonld (change the town name and URL per page).
4. Add 03-about-page-schema.jsonld to /about/ only.
5. Apply the rows in 04-titles-and-descriptions.csv in each page's SEO settings.
6. Work through 05-copy-and-offsite.md (copy edits on the site, then directory corrections).
7. Test each page in Google's Rich Results Test and re-check with URL Inspection in Search Console.

## TO CONFIRM

- [ ] TO CONFIRM: BlogPosting datePublished/dateModified, post images and human author
- [ ] TO CONFIRM: Google review count behind the '5.0 Google Rating'
- [ ] TO CONFIRM: Jason Walls is treated as founder based on About text; confirm
- [ ] TO CONFIRM: Ownership of the Facebook and Instagram profiles (linked from the site; not fetched)
- [ ] TO CONFIRM: Panel brands and price ranges for the panel-upgrade and EV pages
- [ ] TO CONFIRM: ROC #359404 status at the Arizona ROC (only the site claim was checked)
- [ ] TO CONFIRM: The W Happy Valley Rd suite address and Saturday hours shown on Yelp/BuildZoom
- [ ] TO CONFIRM: The owner photo used as image in fixes/01 is a genuine, unedited photo
- [ ] TO CONFIRM: Whether estimates are ever free, or always the $189 diagnostic credited toward the repair
- [ ] TO CONFIRM: Whether the 12 images with AI-generation metadata (incl. the owner portrait) were generated or only edited
- [ ] TO CONFIRM: Which Google Business Profile the share.google/irUPjsYdrE3FLVvr5 link resolves to (not fetchable here); replace with the stable Maps CID URL once confirmed
- [ ] TO CONFIRM: foundingDate (none published; "8+ Years Exp." is the owner's experience, not company age)
- [ ] TO CONFIRM: priceRange
- [ ] TO CONFIRM: streetAddress and geo (not shown; do not add for a service-area business unless the owner wants it public)
