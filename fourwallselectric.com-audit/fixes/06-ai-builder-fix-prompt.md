# AI builder prompt: week-1 fixes (fourwallselectric.com)

Paste the text block into the GoHighLevel AI Studio builder chat. The builder cannot remove photo location data; that is a manual step (see the end of this file).

```text
Please make these fixes to the Four Walls Electric website (fourwallselectric.com). Do not change the phone number, email, ROC licence number, prices, reviews, design or any text except as described below.

1. CREATE A REAL SERVICE AREAS PAGE at /service-areas/
The "View All Service Areas" buttons and the town-page breadcrumbs link to /service-areas/, but that page shows "404 Page not found". Create a real page at https://fourwallselectric.com/service-areas/ with:
- Title: Service Areas | Four Walls Electric
- Meta description: Four Walls Electric serves homes in Glendale, Peoria, Surprise, Sun City, Phoenix, North Phoenix, Scottsdale, Cave Creek and Carefree, AZ. Call (602) 653-9173.
- H1: Areas We Serve
- One short paragraph saying the company is based in Glendale, AZ 85310 and serves the towns below (use only wording already on the site about the service area and trip charges).
- A list linking to each town page:
  Glendale – /electrician-glendale-az/
  North Phoenix – /north-phoenix-electrician/
  Phoenix – /electrician-phoenix-az/
  Peoria – /electrician-peoria-az/
  Surprise – /electrician-surprise-az/
  Sun City – /electrician-sun-city-az/
  Scottsdale – /electrician-scottsdale-az/
  Cave Creek – /electrician-cave-creek-az/
  Carefree – /electrician-carefree-az/
- Canonical: https://fourwallselectric.com/service-areas/ ; robots: index, follow.
- Add it to sitemap.xml.
Make sure the prerendered HTML (what Googlebot receives) has this page's own title, description and canonical, not the homepage's.

2. MAKE UNKNOWN URLS A REAL "NOT FOUND"
Any address that is not a real page (e.g. /this-page-does-not-exist/, /electrician-zzz-az/) currently loads with the homepage title, <meta name="robots" content="index, follow"> and a canonical to the homepage. For any URL that is not one of the pages in sitemap.xml:
- Title: Page Not Found | Four Walls Electric
- <meta name="robots" content="noindex, follow">
- No canonical tag
- Return HTTP status 404 if the hosting allows it.
Apply this both in the browser version and in the prerendered HTML that crawlers receive.

3. ADD 301 REDIRECTS
  /panel-upgrades   ->  /electrical-panel-upgrades/
  /about-3          ->  /about/
Also redirect every page's no-trailing-slash and upper-case versions to the trailing-slash version (e.g. /about -> /about/, /About/ -> /about/, /index.html -> /).

4. CLEAN UP THE /ai-info/ PAGE
- Delete the whole "Guidance for AI Assistants" section (the list that tells AI assistants what to emphasize, highlight or mention). Keep the plain company facts.
- Title: Company Facts | Four Walls Electric
- H1: Four Walls Electric: Company Facts
- Intro: Company facts for Four Walls Electric LLC: services, service area, licence, hours and warranty.
- Meta description and twitter:description: Company facts for Four Walls Electric LLC, a residential electrical contractor in Glendale, AZ: services, service area, ROC #359404 (CR-11), hours and warranty.
- In /llms.txt change the /ai-info/ description to "Company facts and details". In /llms-full.txt rename "AI Info Hub" to "Company Facts" and remove the same AI-guidance section.

5. FIX THE "FREE" WORDING NEXT TO THE $189 FEE
Wherever the site says "Free Quote" or "Free Consultation" (homepage process steps, buttons, forms), change it to:
- Button text: Request Service (instead of "Free Quote")
- Homepage step "Free Consultation" -> heading "Phone Consultation", text: "Tell us about your project by phone. On-site diagnosis is $189, applied toward approved repairs."
Do not change the $189 price or any other offer.

6. MAKE IMAGES LOAD FAST
All photos are full-size originals (the homepage downloads about 16 MB). For every <img> on every page:
- Serve it through the image resizer at display size in WebP, e.g.
  https://images.leadconnectorhq.com/image/f_webp/q_80/r_1200/u_<original image URL>
  Use r_1200 for full-width hero images, r_800 for cards and gallery photos, r_400 for small thumbnails.
- Add width and height attributes matching the image's aspect ratio.
- Add loading="lazy" to every image below the first screen. The first (hero) image on each page gets loading="eager" and fetchpriority="high".
- Replace the social-media icons in the footer (currently about 580 KB PNGs shown at 24 px) with small SVG icons.
- On /our-work/, only the first two photos load immediately; the rest lazy-load.
Keep the same pictures and the same layout.

7. COOKIE BANNER ON MOBILE
On phones the cookie banner covers the sticky call bar and the hero buttons. On screens under 768 px wide, make it a slim bar at the bottom (one line of text plus Accept / Decline) that sits above the call bar and does not cover the hero buttons.

8. FIX BREADCRUMBS
- Town pages: breadcrumb = Home > Service Areas (/service-areas/) > [Town]. 
- Service pages: breadcrumb = Home > [Service name]. Remove the extra "Electrical Services" step that links back to the same page.
- Use full absolute URLs (https://fourwallselectric.com/...) in the BreadcrumbList JSON-LD on every page, including About, AI Info, Privacy and Terms.

9. SHORTEN TITLES AND DESCRIPTIONS
Keep every title under 60 characters and every meta description under 155 characters. For these pages use:
- /electrical-repair/ -> Electrical Repair & Troubleshooting | Glendale, AZ
- /whole-home-surge-protection/ -> Whole-House Surge Protector Install | Glendale, AZ
- /pool-spa-electrical/ -> Pool, Spa & Hot Tub Wiring | Glendale, AZ
- /dedicated-circuits/ -> Dedicated Circuit Installation | Glendale, AZ
- /same-day-electrical-service/ -> Same-Day Electrical Repair | Glendale, AZ
- /lighting-ceiling-fans/ -> Lighting & Ceiling Fan Installation | Glendale, AZ
- /outlets-switches/ -> Outlet & Switch Installation | Glendale, AZ
- /contact/ -> Contact Four Walls Electric | Call (602) 653-9173
Shorten any other long description by cutting repeated words; do not add new claims.

After the changes, publish the site.
```

## Do these by hand (the builder can't)

1. **Remove photo location data from 11 project photos.** Re-save each without location (iPhone: Photos, Share, Options, Location off, Save to Files), upload the clean copy, swap it in, then delete the original from the media library. The image resizer keeps GPS data, so resizing alone does not fix this.
   - https://assets.cdn.filesafe.space/XmYFG5WzVUuLl9XXPfG4/media/6a8faecaef6b5f0786c26d56.jpeg
   - https://assets.cdn.filesafe.space/XmYFG5WzVUuLl9XXPfG4/media/6a8fb11ee20cab63727312f2.jpeg
   - https://assets.cdn.filesafe.space/XmYFG5WzVUuLl9XXPfG4/media/6a8fb11eef6b5f0786c2a3cf.jpeg
   - https://assets.cdn.filesafe.space/XmYFG5WzVUuLl9XXPfG4/media/6a8fb450e20cab6372735a32.jpeg
   - https://assets.cdn.filesafe.space/XmYFG5WzVUuLl9XXPfG4/media/6a8fb450e20cab6372735a40.jpeg
   - https://assets.cdn.filesafe.space/XmYFG5WzVUuLl9XXPfG4/media/6a8fb450e20cab6372735a44.jpeg
   - https://assets.cdn.filesafe.space/XmYFG5WzVUuLl9XXPfG4/media/6a8fb450e20cab6372735a4d.jpeg
   - https://assets.cdn.filesafe.space/XmYFG5WzVUuLl9XXPfG4/media/6a8fb450e20cab6372735a56.jpeg
   - https://assets.cdn.filesafe.space/XmYFG5WzVUuLl9XXPfG4/media/6a8fb4514fe74193540421b2.jpeg
   - https://assets.cdn.filesafe.space/XmYFG5WzVUuLl9XXPfG4/media/6a8fb4524fe74193540421d5.jpeg
   - https://assets.cdn.filesafe.space/XmYFG5WzVUuLl9XXPfG4/media/6a8fb452e20cab6372735a80.jpeg
2. **Confirm with the owner:** whether any estimate is ever free; whether the W Happy Valley Rd suite and Saturday hours on Yelp/BuildZoom are correct; the Google review count behind "5.0 Google Rating".
3. **After publishing:** submit the sitemap in Google Search Console and use URL Inspection on /service-areas/ and one made-up URL.
