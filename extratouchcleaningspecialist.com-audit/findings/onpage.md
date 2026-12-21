# On-Page SEO

Score: 58 - Titles/descriptions exist, are unique and within length, canonicals fine, all images have alt. Held back by weak keyword/city targeting in titles, typo 'Flloor', duplicate H1s on 2 pages, 13 'Button' anchors, thin content (175-359 words), generic AI-caption alt text, no internal links beyond nav.

## What works
- Every page has unique title (42-52 chars) and meta description (130-160 chars); OG/Twitter tags present.
- One H1 on home/about/reviews; all 38 images checked have alt text (home 26, others 3 each).
- Nav anchors are descriptive ('Deep Carpet Cleaning', 'Tile and Grout Clean') with deep anchors to service sections.
- Home H2 includes 'Carpet Cleaning needs in Sandy, UT' and an 'Areas we Serve' section naming 12 areas.

## Findings

### 1. [High] Titles lack service + city keywords
Home title 'Extra Touch Cleaning | Your Partner for a Clean Home' (52) has no service or city; reviews/about are brand-only. Only /carpet-cleaning has a service keyword and none have 'Sandy, UT'.
- Fix: Apply fixes/04-titles-and-descriptions.csv (keyword+city led, <=60 chars).
- Effort: Low | Surface: Codebase/CMS | Verify: Check <title> in each page's source.

### 2. [High] Typo in /floor-and-vent-cleaning title: 'Flloor'
Title 'Flloor and Vent Cleaning Services | Extra Touch' (and og/twitter title).
- Fix: Correct title; see CSV proposal.
- Effort: Low | Surface: Codebase/CMS | Verify: View source title.

### 3. [Medium] Home meta description is 160 chars and generic; 404 reuses homepage-like description
Home description is 160 chars (may truncate), no city/service. Reviews description 130 chars (short).
- Fix: Replace with CSV descriptions (148-155 chars).
- Effort: Low | Surface: Codebase/CMS | Verify: len(meta description).

### 4. [Medium] Duplicate H1 'Experience the Extra Touch' on /carpet-cleaning and /floor-and-vent-cleaning
Both pages have two H1s (crawl-summary h1 arrays; page_checks multiple-h1 Low); the second is a brand tagline in a footer/CTA block. Also heading-level-skip flagged.
- Fix: Change second H1 to a styled div or H2; keep one keyword H1 per page. Consider H1 with city: 'Carpet Cleaning in Sandy, UT'.
- Effort: Low | Surface: Codebase/CMS | Verify: grep -c '<h1' per page = 1.

### 5. [Medium] Home H1 'Discover the Extra Touch Difference' has no keyword
Keyword/city phrase appears only in an H2.
- Fix: Make H1 'Carpet, Tile & Vent Cleaning in Sandy, UT' or similar.
- Effort: Low | Surface: Codebase/CMS | Verify: View H1.

### 6. [Medium] 13 gallery links with anchor text 'Button' all pointing to home
crawl-summary home links: 13 anchors text 'Button' href=/ ('See our work'); meaningless anchors and self-links, wasted link equity. page_checks links-without-text flags additional icon links (phone/mail/logo).
- Fix: Remove links from gallery images or point to /carpet-cleaning; set aria-labels on icon links.
- Effort: Low | Surface: Codebase/CMS | Verify: Count anchors with text 'Button' = 0.

### 7. [Medium] Mis-targeted/ambiguous internal anchors
Home links 'Floor & Vent Cleaning' to /house-cleaning (404); 'Tile & Grout Cleaning', 'Vent Cleaning' cards link to generic page without anchor; image captions used as anchor text ('A person is cleaning a rug with a machine.').
- Fix: Link cards to the specific service sections or dedicated pages with descriptive anchors; give linked images short alt.
- Effort: Low | Surface: Codebase/CMS | Verify: Review home anchor list.

### 8. [High] Thin content and no service/location pages
Rendered word counts: home 359, floor 338, carpet 298, about 297, reviews 175 (<200 flagged thin-content). Every service (e.g. stain removal, flood restoration, tile & grout, air duct) is only a sub-section; no city pages despite 12 areas listed.
- Fix: Expand each service to 500+ words with process, FAQs, what's included; build dedicated pages for top services and Sandy/Draper/Midvale/Cottonwood Heights. Add facts only the owner can confirm (TO CONFIRM).
- Effort: High | Surface: Codebase/CMS | Verify: Word count per page.

### 9. [Low] Image alt text is auto-captioned, generic, and not keyword-aware
Alt examples: 'A vacuum cleaner is sitting on a dirty carpet in a living room.'; 'A blue dryer is sitting on a carpet in a room.' (flood restoration image). All present, but no service/location relevance; logo alt fine.
- Fix: Rewrite alt for key images, e.g. 'Carpet stain removal in a Sandy, UT home' only if accurate (TO CONFIRM work location).
- Effort: Low | Surface: Codebase/CMS | Verify: Review alt attributes.

### 10. [Medium] Reviews page only 175 words with no review content crawled/structured
reviews page is a thin shell, likely a widget (blocked hosts in render). No Review/AggregateRating markup (do not add unless real).
- Fix: Display several real testimonials as HTML text with names/dates and link to Google/Yelp profiles.
- Effort: Medium | Surface: Codebase/CMS | Verify: View reviews page text without JS.

### 11. [Low] Weak sharing metadata
twitter:card=summary on all pages; same og:image for every page.
- Fix: Use summary_large_image and unique images on service pages.
- Effort: Low | Surface: Codebase/CMS | Verify: Social debugger.

## Notes
- Proposed rewrites: /home/user/Claude-SEO-Agent/extratouchcleaningspecialist.com-audit/fixes/04-titles-and-descriptions.csv
- Heading outline home: H1 + H2s 'Extra Touch Cleaning Specialist serving your Carpet Cleaning needs in Sandy, UT', 'All your Carpet Cleaning needs', 'Read our Reviews', 'Areas we Serve', 'See our work', "We're here when you need us".
