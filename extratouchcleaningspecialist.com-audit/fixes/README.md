# Ready-to-Paste Fix Kit: extratouchcleaningspecialist.com

The website is built on **Duda**. Every change below is made in the Duda editor, except the off-site tasks.

## Before you paste: TO CONFIRM with the owner

Anything marked `TO CONFIRM` in these files must be checked with the owner first. Never publish a guessed licence number, rating, price or year.

- Licence number. The footer shows "License #" with no number.
- Real hours, and whether 24-hour water-damage service is really offered.
- Owner name, founding year, insurance and certifications (IICRC, NADCA).
- Which towns are actually served.
- Price ranges or minimum charge.
- The official business name to use everywhere.
- The Google Business Profile, Yelp and Facebook links.

## Files

| # | File | Where it goes | Ready? |
|---|---|---|---|
| 1 | `01-organization-schema.jsonld` | Duda: **Site Settings → Head HTML** (all pages), wrapped in a JSON-LD script tag (type application/ld+json). Then remove or turn off the old business-info schema so there is only one. | After confirming the sameAs links and moving the logo onto the site |
| 2 | `02-page-schema.jsonld` | The head of each service page (**Page Settings → SEO → Head HTML**). | After filling in TO CONFIRM fields |
| 3 | `03-robots-or-llms.txt` | Duda **SEO settings → llms.txt** (it replaces the auto-generated file). | After filling in TO CONFIRM lines |
| 4 | `04-titles-and-descriptions.csv` | Each page: **Page Settings → SEO → Title / Description**. | Yes. Rows marked TO CONFIRM need checking first. |
| 5 | `05-copy-and-offsite.md` | Site copy fixes, About-page trust block, FAQ list, off-site profile tasks. | Copy fixes yes; trust block after confirming facts |

## Quick checks after publishing

1. Open every homepage link. None should go to `/house-cleaning`.
2. Use View Source on each page. Each page should have one `<title>` containing the service and "Sandy, UT", and exactly one H1.
3. Run Google's Rich Results Test on the home page and one service page. There should be 0 errors.
4. Open `/llms.txt`. It should show the phone number, service areas and services.
5. Open `https://extratouchcleaningspecialist.com/` (no www). It should load securely and switch to the www address.
