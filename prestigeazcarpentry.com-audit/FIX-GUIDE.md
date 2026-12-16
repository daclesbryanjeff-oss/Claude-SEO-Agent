# Fix Guide: prestigeazcarpentry.com

A step-by-step list of what to fix, in order. Most steps are done inside GoHighLevel (GHL). Menu names can differ slightly between GHL plans. If a setting isn't where this guide says, search GHL's help center for the setting name or ask GHL support.

> **Re-check on 2026-12-16 (after the second round of fixes, score 68/100):**
> - **Done:**
>   - Canonicals on every page, including the homepage and Renovation page.
>   - The Call Now phone link and the contact-page email link.
>   - robots.txt, sitemap and llms.txt.
>   - Noindex on /thankyou.
>   - Review stars removed from the structured data.
>   - One H1 heading per page.
>   - "30+ years" used consistently.
>   - The /thankyou title typo.
> - **Still to do:**
>   - Submit the site in Google Search Console.
>   - Ask GHL support to stop the preview links from being indexed.
>   - Change the last "ROC 262618" badge in the homepage hero.
>   - Replace the "Do It All Contracting" testimonial.
>   - Speed up the homepage video and the project photos.
>
> See `FULL-AUDIT-REPORT.md` for the details.

**Before starting, get these answers from the owner:**
- [x] Which phone number is correct: (520) 675-5151 (confirmed)
- [x] Which email is correct: albert@prestigeazcarpentry.com (confirmed)
- [ ] Which licence number is correct: ROC 362618 or ROC 262618?
- [ ] Years in business: 20+ or 30+?
- [ ] Is "Do It All Contracting" an old business name, or is that review about someone else?
- [ ] Does the business really work in the Phoenix area?

---

## Week 1: Urgent fixes

### 1. Fix the canonical setting on every page (most important)
**Problem:** almost every page tells Google "ignore me, show the Contact page instead." That's why the site doesn't show up in Google.

**How to fix:**
1. In GHL, go to **Sites → Websites** and open the website.
2. Open the first page in the editor and click **Settings** (gear icon) → **SEO Meta Data**.
3. Find the **Canonical URL** field. Either:
   - change it to the page's own address (e.g. the Tucson page gets `https://prestigeazcarpentry.com/TucsonAZ`), or
   - clear it, so GHL uses the page's own address automatically.
4. Save and publish.
5. Repeat for **all 24 pages**, including Home, About and Contact.
6. If the wrong canonical still appears, check **Settings → Custom Code / Tracking Code (Head)**. Someone may have pasted a `<link rel="canonical">` line there. Delete it.

**Check it worked:** open any page in Chrome, right-click → **View page source**, and search for `canonical`. It should show that page's own address, not `/contact`.

### 2. Fix the "Call Now" button and the email link
**Problem:** the button shows one number but dials another. The email link goes to a misspelled address.

**How to fix:**
1. In the editor, click the **Call Now** button (top bar and hero) → set its action to **Call** with the correct number, written like `+15206755151`.
2. Do this on every page that has the button (23 pages). If the header is a shared section, fixing it once fixes all pages.
3. On the **Contact** page, click the email link and change it to the correct email.

**Check it worked:** on a phone, tap Call Now. It should dial the number shown on screen.

### 3. Fix the licence number
1. Confirm the correct number at the Arizona Registrar of Contractors (azroc.gov → contractor search).
2. On the homepage hero, change the wrong number so the same ROC number appears everywhere on the site.

### 4. Remove duplicate pages
**Problem:** the same page exists at several addresses (`/home` and `/`, `/Renovation` and `/renovation`, `/HomeAdditions` and `/homeadditions`).

**How to fix:**
1. In GHL, go to **Sites → URL Redirects** (sometimes under Settings → Domains) and add 301 redirects:
   - `/home` → `/`
   - `/Renovation` → `/renovation`
   - `/HomeAdditions` → `/homeadditions`
2. In the menu, point the **Home** link to `/` instead of `/home`.

### 5. Add a sitemap and a robots.txt
**Problem:** there is no sitemap, and robots.txt is an empty file.

**How to fix:**
1. In GHL, go to **Settings → Domains**, open the domain's options, and look for **XML Sitemap**. Generate it and include all real pages, but not `/home`, privacy or terms.
   - If GHL can't generate one, use the ready-made file `fixes/06-sitemap.xml`.
2. In the same place, open **Robots.txt** and paste:
   ```
   User-agent: *
   Allow: /
   Sitemap: https://prestigeazcarpentry.com/sitemap.xml
   ```

**Check it worked:** visit `prestigeazcarpentry.com/sitemap.xml` and `prestigeazcarpentry.com/robots.txt`. Both should show content.

### 6. Set up Google Search Console
1. Go to search.google.com/search-console and add `prestigeazcarpentry.com` as a **Domain** property. It's verified by adding a TXT record in the domain's DNS settings.
2. Go to **Sitemaps** and submit `sitemap.xml`.
3. Use **URL Inspection** on the homepage, the 4 service pages and the Tucson page, and click **Request Indexing** on each.

### 7. Clean up the GHL preview copies
**Problem:** Google is showing draft or preview copies of the pages (`app.gohighlevel.com/v2/preview/...`) instead of the real website.

**How to fix:**
1. In GHL, delete any old or unused websites and funnels that are copies of these pages.
2. Ask GHL support how to keep preview pages out of Google.
3. Once steps 1, 5 and 6 are done, Google should switch to showing the real domain within a few weeks.

---

## Weeks 2–3: Speed, trust and listings

### 8. Speed up the homepage
- Replace the homepage background **video** (4.4 MB) with a still photo. If the video must stay, add a small **poster image** and compress the video to under 1 MB.

### 9. Shrink the project photos
- On **Our Projects**, five photos are 4.5–6.3 MB each. Resize them to about **1600 px wide**, save as JPG or WebP (under 300 KB each), and re-upload.
- Free tools that do this: squoosh.app or tinypng.com.

### 10. Fix the headings
Each page should have exactly **one** main heading (H1).
- **Homepage and Contact page:** in the form block, change "Get a Free Estimate" and "We respond quickly" from H1 to H2 or H3.
- **Sahuarita page:** change the top heading from H2 to H1.

### 11. Fix the reviews and business info code
1. In GHL, find where the business info code (JSON-LD) is pasted. It's usually **Settings → Custom Code / Tracking Code (Head)**, or each page's custom code.
2. Delete the existing block that contains `"review"` and `"aggregateRating"`.
3. Paste in `fixes/01-organization-schema.jsonld` (after confirming the phone number).
4. On service and town pages, also add the matching block from `fixes/02-page-schema.jsonld`.
5. Remove the "Do It All Contracting" testimonial from the page if it isn't about Prestige.

**Check it worked:** test a page at validator.schema.org. It should show no errors.

### 12. Improve page titles and descriptions
- Use `fixes/04-titles-and-descriptions.csv`. For each page, copy the new title and description into **Settings → SEO Meta Data**.

### 13. Contact page and mobile cookie banner
- Add the business **address** and a **Google Map** to the Contact page.
- Make the cookie banner smaller on mobile, because right now it covers the "Free Estimate" button.

### 14. Set up listings outside the website
Use the **exact same** business name, phone and address everywhere:
- **Google Business Profile** (business.google.com): complete every field, add photos and services, and link to the website.
- **Directories:** BBB, Houzz, Angi, Yelp, Nextdoor and BuildZoom.
- Copy-ready text for these profiles is in `fixes/05-copy-and-offsite.md`.

---

## Month 2: Content

### 15. Rewrite the town pages
Each of the 10 town pages needs real local content, not just a swapped town name:
- Projects completed in that town, with photos
- Local permit or inspection notes
- Types of homes and buildings typically built there

If the business doesn't actually work in the Phoenix area, remove that page and redirect it to the homepage.

### 16. Expand the service pages
Add to each of the 4 service pages:
- **How the job works:** step by step.
- **Details:** materials and typical timelines.
- **Proof:** one project example with photos.

### 17. Collect reviews
Ask recent builders, contractors and homeowners for Google reviews. Send them the review link from the Google Business Profile.

### 18. Add a "Send Plans / Request a Bid" option
Builders and general contractors want to send plans. Add an upload field or a separate bid-request form on the Contact page.

---

## Check-up on January 15, 2027
- [ ] Every page's canonical shows its own address (View page source → search "canonical")
- [ ] Searching `site:prestigeazcarpentry.com` on Google shows the real pages
- [ ] Search Console shows the sitemap as "Success"
- [ ] Call Now dials the right number, and the email link works
- [ ] PageSpeed Insights (pagespeed.web.dev) mobile score has improved
- [ ] Google Business Profile is live with matching details
