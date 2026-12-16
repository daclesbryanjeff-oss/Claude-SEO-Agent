# Ready-to-Paste Fix Kit: prestigeazcarpentry.com (audit 2026-12-16)

Work through it in this order. Step 0 matters most: until it's fixed, every other change has little effect on Google.

## Step 0: Canonical tags (do first, ~1 hour)
In GoHighLevel, open each page's **SEO / page settings** and set its canonical URL to the page's own address, or clear the field so GHL outputs a self-canonical. Today 22 pages point to `/contact`, and `/MaranaAZ` and `/contact` point to `/about`. Also check the site-wide **Custom Code / Head tracking code** for a pasted `<link rel="canonical">`. The exact GHL field label depends on the plan (TO CONFIRM).

Verify each page afterwards. The output should be the page's own URL:
```bash
curl -s https://prestigeazcarpentry.com/TucsonAZ | grep -o '<link rel="canonical"[^>]*>'
```

## Files

| # | File | Where it goes | Ready? |
|---|------|---------------|--------|
| 1 | `01-organization-schema.jsonld` | Replaces the current LocalBusiness JSON-LD on every page (removes self-reviews) | Confirm phone first |
| 2 | `02-page-schema.jsonld` | Two documents: Service + BreadcrumbList for a service page and a city page. Copy the pattern to the others | Confirm first |
| 3 | `03-robots-or-llms.txt` | `/robots.txt` (with the Sitemap line) and an optional `/llms.txt` | Confirm first |
| 4 | `04-titles-and-descriptions.csv` | GHL page SEO title and description, plus 3 duplicate-URL redirect rows | Yes, except rows whose notes say TO CONFIRM |
| 5 | `05-copy-and-offsite.md` | On-page copy fixes plus GBP and directory profile setup | Confirm first |
| 6 | `06-sitemap.xml` | `/sitemap.xml` (19 canonical URLs), or enable GHL's built-in sitemap | Yes |

## Other site changes (no file needed)
- **Redirects (301):** `/home` → `/`, `/Renovation` → `/renovation`, `/HomeAdditions` → `/homeadditions`. Point the nav "Home" link at `/`.
- **Preview URLs:** unpublish or delete old GoHighLevel preview/funnel copies (`app.gohighlevel.com/v2/preview/...`). Ask GHL support how to keep previews out of Google.
- **Phone links:** every "Call Now" link should be `tel:+1XXXXXXXXXX` with the confirmed number. Today they dial (520) 445-5824.
- **Email link:** the `/contact` mailto should match the visible address `albert@prestigeazcarpentry.com`.
- **Headings:** one H1 per page. Change "Get a Free Estimate" and "We respond quickly" in the form block to H2/H3, and make the `/sahuarita` hero heading an H1.
- **Homepage video:** replace the 4.4 MB hero video with a compressed image, or add a lightweight poster image.
- **Project photos:** re-upload the /OurProjects photos at about 1600px wide (today five are 4.5–6.3 MB each).
- **Cookie banner:** make it smaller on mobile so it doesn't cover the "Free Estimate" button.

## TO CONFIRM (owner must answer before publishing)
- Correct phone number: (520) 675-5151 or (520) 445-5824. The schema fix uses 675-5151.
- Correct email: `albert@prestigeazcarpentry.com` or `albert@prestigecarpentry.com`.
- ROC licence number: 362618 or 262618. Check it on the AZ Registrar of Contractors and keep only the right one.
- Years in business ("20+" or "30+") and "500+ structures framed".
- Is "Do It All Contracting" a former or related business name, or is that testimonial misattributed? Remove it if it isn't about Prestige.
- Is the Greater Phoenix Valley really served? If not, remove that page.
- The Google Business Profile URL, its category, and the Facebook business page URL (for `sameAs`).
- Owner job title, insurance/bonding details and founding date, if they should appear in schema.
