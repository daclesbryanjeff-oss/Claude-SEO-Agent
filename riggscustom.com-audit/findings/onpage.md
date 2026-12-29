# On-Page SEO findings: riggscustom.com (2026-12-29)

Score: 62/100. Strong service-page titles, descriptions and single H1s, offset by duplicated metadata on 4 other pages, wrong og:url, thin hub pages and templated city pages.

## What works
- Every page has exactly one H1; home and service H1s carry service + Chandler, AZ
- Six service pages have unique titles (52-57 chars) and descriptions (143-152 chars)
- Every sitemap page is linked from all 22 others (header/footer); service and city anchors are descriptive in navigation and footer
- All images have alt text; OG and Twitter card tags present on every page

## Findings

### [High] Homepage title and description reused on /services, /locations, /privacy-policy, /terms-and-conditions
All five pages: "Home Remodeling Contractor Chandler AZ | Riggs Custom" and the same 142-char description (also in og/twitter tags). The browser shell carries it for every URL before JS runs.
- Fix: Apply fixes/04-titles-and-descriptions.csv. (effort Low; Codebase/CMS)
- Verify: No two sitemap URLs share a title or description

### [Medium] og:url is the homepage on 16 pages; one og:image site-wide
Same 16 pages as the canonical bug have og:url https://riggscustom.com/, so shares may collapse to the homepage. All pages use the same og:image; no og:site_name.
- Fix: Set og:url to the page URL with the canonical fix; add page-specific images. (effort Low; Codebase/CMS)
- Verify: og:url equals the page URL

### [Medium] Header email link text does not match its address
Top-bar link shows "info@riggscustom.com" but href is mailto:riggscustomrenovations@gmail.com (all checked raw pages: home, about, contact, gallery, locations). A second link on the same pages points to info@.
- Fix: Point both at one confirmed mailbox (which one is TO CONFIRM). (effort Low; Codebase/CMS)
- Verify: mailto href equals visible address

### [Medium] Thin hub pages
Visible body words per page_checks: /locations 114, /gallery 156, /services 174.
- Fix: Add short useful copy: service summaries, project descriptions, area overview. (effort Medium; Codebase/CMS)
- Verify: Each hub has meaningful unique copy

### [Medium] Metadata claims not matched by page content
/testimonials description names Phoenix, but the 4 reviews shown are Gilbert, Chandler, Scottsdale and Mesa. /gallery description names commercial renovations, but filters and image alts show only Kitchens, Bathrooms, Full Home and Flooring. Testimonials page also says "hundreds of satisfied homeowners" (TO CONFIRM).
- Fix: Use the CSV descriptions; substantiate or remove the "hundreds" claim. (effort Low; Codebase/CMS)
- Verify: Descriptions list only what the page shows

### [Low] Gallery image alt text is generic and repeated
15 gallery images share alt="Bathrooms Remodel".
- Fix: Describe each photo truthfully (room, work done, city only if known). (effort Medium; Codebase/CMS)
- Verify: Alt values are distinct and descriptive

### [Low] Generic "Learn More" anchors on service cards
6 "Learn More" links on 17 pages (page_checks).
- Fix: Use "Kitchen remodeling details" or similar, or make the card heading the link. (effort Low; Codebase/CMS)
- Verify: No generic-anchor-text finding

### [Low] Heading level skips and icon phone link without a name
heading-level-skip on 19 pages; a tel:4804636651 link with no accessible text on all 23 pages.
- Fix: Use sequential headings; add aria-label "Call (480) 463-6651". (effort Low; Codebase/CMS)
- Verify: page_checks clean

### [Low] One title over 60 characters
/locations/apache-junction title is 61 characters.
- Fix: Use CSV title. (effort Low; Codebase/CMS)
- Verify: Length <=60

### [Info] Inconsistent experience figures
"15+ Years Experience" and "8 years" of project management both appear; they may measure different things. The "18+ years old" line in terms is an age requirement, not an experience claim. TO CONFIRM.
- Fix: Confirm and state each figure with what it measures. (effort Low; Codebase/CMS)
- Verify: Owner confirmation

## Notes
- Scores are judgement based on observed evidence, not a search-performance measure; no keyword volume or ranking data.
- page_checks.py --file run on all 23 prerendered (*.raw.html) pages.
