# Fix prompt for the GoHighLevel AI site builder (riggscustom.com)

Copy everything inside the box below and paste it into the GoHighLevel AI Studio / site builder chat. It covers only items the re-audit (2026-12-29) found still broken.

```text
Please make the following fixes to the Riggs Custom Renovations website (riggscustom.com). Do not change any other content, design, prices, reviews, phone number, email or licence number.

1. CONTACT FORM – make sure leads are not lost
   In the contact form submit handler (the fetch to services.leadconnectorhq.com/.../webhook-trigger/contact-form):
   a) After the fetch, check the response. If response.ok is false, throw an error so the "Something went wrong – please try again or call us" message shows, and do NOT navigate to /thank-you.
   b) Add the SMS consent checkbox value to the data sent to the webhook, e.g. sms_consent: true/false (the checkbox with id "sms_consent"). Send it in both the webhook payload and the external form tracking call.

2. PAGE TITLES AND DESCRIPTIONS – these four pages currently reuse the homepage title. Set:
   - /services
     Title: Remodeling Services in Chandler AZ | Riggs Custom
     Description: Kitchen, bathroom and full home remodeling, flooring, interior painting and commercial renovation from Riggs Custom Renovations in Chandler, AZ.
   - /locations
     Title: Remodeling Service Areas in Arizona | Riggs Custom
     Description: Riggs Custom Renovations serves Chandler, Gilbert, Mesa, Tempe, Scottsdale, Queen Creek, Apache Junction and Phoenix. See your city and request a quote.
   - /privacy-policy
     Title: Privacy Policy | Riggs Custom Renovations
     Description: How Riggs Custom Renovations collects, uses and shares your information, including cookies and tracking, data security and your privacy choices.
   - /terms-and-conditions
     Title: Terms and Conditions | Riggs Custom Renovations
     Description: Terms for the Riggs Custom Renovations text messaging program: consent, opting out, help, message frequency and rates, carrier disclaimer and privacy.
   Also update og:title, og:description, twitter:title and twitter:description on those pages to match.

3. THANK-YOU PAGE
   Set /thank-you to <meta name="robots" content="noindex, follow"> and title "Thank You | Riggs Custom Renovations". Keep it out of the sitemap.

4. PAGE NOT FOUND
   Unknown URLs (for example /locations/zzz or /anything-made-up) currently show a page with status 200. Only the 8 real city slugs (gilbert, chandler, mesa, tempe, scottsdale, queen-creek, apache-junction, phoenix) should render a location page. Every other unknown URL should show a "Page not found" page with links to Home, Services and Contact, a noindex robots tag, and HTTP status 404 if the platform allows it.

5. ROBOTS.TXT
   Replace robots.txt with:
   User-agent: *
   Allow: /
   Sitemap: https://riggscustom.com/sitemap.xml

6. MOBILE WIDTH
   On the service pages (/services/*) and location pages (/locations/*), something is 19px wider than the screen at 390px wide, so the page scrolls sideways. Find the element that overflows and fix it (e.g. max-width: 100%, remove fixed widths or negative margins). Do not hide overflow on the body as a workaround.

7. IMAGES – speed
   a) Add loading="lazy" and decoding="async" to every image that is not in the first screen (hero). Keep the hero image eager with fetchpriority="high".
   b) Add width and height attributes to every <img> matching the image's real aspect ratio.
   c) Serve images through the platform's resized/optimized image URL (max about 1600px wide, WebP if available) instead of the full-size original files.

8. FAQ ANSWERS
   On the home page and service pages, make the FAQ answers part of the page HTML (rendered but collapsed), not only inserted when a question is clicked. The text must match the FAQPage schema exactly.

9. BUSINESS SCHEMA
   The site has two separate business entries in its JSON-LD (Organization with @id https://riggscustom.com/#organization and HomeAndConstructionBusiness with @id https://riggscustom.com/#localbusiness). Merge them into ONE business node with @id https://riggscustom.com/#business, and update every reference (publisher, provider, about, isPartOf) to point to that one @id. Keep the same name, phone, email, ROC number, areaServed and sameAs values. Do not add any rating, review or review count.

After the changes, publish the site.
```

## Do these yourself (the AI builder can't)

- **Photo location data (privacy, most important):** 16 of the 44 live photos still contain GPS data. The builder can't remove it from files that are already uploaded.
  1. Re-export each photo without location data. On iPhone: Share → Options → turn off Location. On a computer: use a tool that removes EXIF data.
  2. Resize each photo to about 2000px wide.
  3. Upload the new photos and swap them into the pages.
  4. Delete the original uploads from the media library.
- **City pages:** the AI builder shouldn't invent local facts. For each city, give it real details to add: projects you completed there, the neighbourhoods you work in, any local permit notes, and a real review from that city.
- **Trust claims:** before keeping "15+ Years", "5.0 Rating" and "Hundreds of Projects" on the homepage, confirm they're true, or remove them.
- **Google Search Console:** submit `https://riggscustom.com/sitemap.xml`. Then use URL Inspection on a city page and click "Request indexing".
