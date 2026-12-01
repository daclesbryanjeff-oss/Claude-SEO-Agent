# On-Page SEO: qolshomecare.com

Score: 82/100

## What works
- All 29 pages have unique titles and unique meta descriptions (0 duplicates) and exactly one H1 each; H1s match title intent.
- Titles consistent pattern '<Topic> | QOLS Home Care'; service/specialty pages use 'in the West Valley, AZ' geo modifier; location pages target 'Home Care in <City>, AZ'.
- Meta descriptions 101-161 chars for 27/29 pages; page_checks found only 1 over-length description (home, 161).
- Open Graph + Twitter card tags present (home: og:image care-at-home.webp, summary_large_image).
- Clean heading hierarchy: no level skips flagged; location/service pages carry 7-11 H2s.
- Strong internal linking: 72-108 anchors per page, every page reachable within 2 clicks from home, 0 anchors without text.
- Descriptive, readable lowercase hyphenated URLs with trailing slash; no query params.

## Findings

### [Medium] Title lengths: 6 titles exceed 60 chars, 2 are under 30
- Evidence: page_checks title-too-long on 6 pages, e.g. /resources/invisible-responsibilities-family-caregiving/ (82 chars), /resources/questions-to-ask-home-care-agency/ (67), /specialty/post-hospital/ (70), /specialty/parkinsons-stroke/ (68), /specialty/alzheimers-dementia/ (67). title-too-short: /about/our-story/ ('Our Story | QOLS Home Care', 26) and /get-care-now/ (29). Length is a display heuristic, not a ranking rule.
- Recommendation: Trim long titles (drop 'in the West Valley, AZ' or shorten topic to <=60). Make short ones descriptive, e.g. 'Our Story: Local Senior Home Care in Sun City, AZ | QOLS' (TO CONFIRM wording) and 'Get Care Now: Free Home Care Consultation | QOLS Home Care'.
- Effort: Low | Surface: Codebase/CMS
- Verify: page_checks --file no longer reports title-too-long / title-too-short.

### [Low] Generic page titles/H1s on About, How It Works, Get Care Now, Resources hub
- Evidence: Titles 'Our Story', 'Meet the Team', 'Why Choose Us', 'How Home Care Works', 'Get Care Now' carry no service/location keywords; H1s equal the title ('How It Works', 'Why Choose Us').
- Recommendation: Add service/location qualifiers in title and H1 where natural (e.g. 'Why Choose QOLS for Home Care in Sun City, AZ').
- Effort: Low | Surface: Codebase/CMS
- Verify: Titles include primary topic and city on these pages.

### [Low] Homepage meta description is 161 chars; one description is thin
- Evidence: Home description 161 chars (page_checks meta-description-too-long). /resources/family-caregiver-plan/ description is 53 chars; /resources/talking-with-parents-about-care/ is 88 chars.
- Recommendation: Trim home by 1+ char; expand the two short descriptions to 120-155 chars with a benefit and CTA.
- Effort: Low | Surface: Codebase/CMS
- Verify: Lengths within 110-160.

### [Low] Generic anchor text on homepage
- Evidence: page_checks generic-anchor-text: 7 generic anchors on / (e.g. 'learn more'-style links).
- Recommendation: Replace with descriptive anchors naming the target service/location (e.g. 'Alzheimer's and dementia care').
- Effort: Low | Surface: Codebase/CMS
- Verify: generic_anchor count 0 on home.

### [Medium] Two resource articles are weakly linked internally
- Evidence: From internal_link_edges: /resources/talking-with-parents-about-care/ has 1 inbound link and /resources/family-caregiver-plan/ has 2 (all others have more); they sit at depth 2 via /resources/ only.
- Recommendation: Link them from relevant service/FAQ/location pages and from sibling articles with descriptive anchors.
- Effort: Low | Surface: Codebase/CMS
- Verify: Each article has >=5 inbound internal links.

### [Low] Thin supporting pages
- Evidence: Rendered word counts: /join-our-team/ 267, /resources/family-caregiver-plan/ 312, /how-it-works/ 314, /resources/talking-with-parents-about-care/ 319; /join-our-team/ and /referral-partners/ have only 1-2 H2s. Length is not itself a ranking factor; check usefulness.
- Recommendation: Expand guides with specific, experience-based content for the four weakest informational pages; leave utility pages as is.
- Effort: Medium | Surface: Codebase/CMS
- Verify: Informational articles >=600 words with answered sub-questions.

### [Info] Header logo/favicon images use empty alt (decorative)
- Evidence: 2 imgs per page have alt='' (favicon.png 54x54 in header/footer); no images are missing the alt attribute (page_checks missing_alt 0). Acceptable if the logo link has accessible text.
- Recommendation: If favicon.png is the brand logo inside a link, give it alt='QOLS Home Care'.
- Effort: Low | Surface: Codebase/CMS
- Verify: Logo has meaningful alt or adjacent link text.

## Notes
- Keyword targeting not measured (no volume data); keyword-discovery.json n-grams are on-site only.
- Depth computed by BFS over internal_link_edges (crawl-summary depth field is 0 for all pages due to sitemap seeding).
