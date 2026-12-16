# On-Page SEO Assessment: prestigeazcarpentry.com (2026-12-16)

**On-Page score: 66/100.** Based on server HTML of all 24 crawled URLs (21 unique pages plus 3 duplicate URLs: `/home`, `/Renovation`, `/HomeAdditions`). Content is strong on keyword targeting; points are lost for heading defects, the over-long titles, duplicate pairs, thin image alt text and a keyword-stuffing meta pattern. Canonical and indexing problems are scored under Technical SEO but they neutralise much of the on-page work.

## Titles
- Lengths (24 URLs): min 35 (/privacy), max 66 (/sahuarita). 10 titles exceed 60 characters (page_checks `title-too-long`, a display heuristic): `/` and `/home` 64, `/TucsonAZ` 63, `/MaranaAZ` 63, `/NogalesAZ` 64, `/GreaterPhoenixValley` 63, `/TubacAZ` 62, `/VailAZ` 61, `/GreenValleyAZ` 61, `/sahuarita` 66. Truncation risk in the tail "Residential & Commercial Experts" suffix. Suggest dropping the suffix or shortening to 55-60.
- Duplicates: only the three pairs caused by duplicate URLs (`/` = `/home`, `/Renovation` = `/renovation`, `/HomeAdditions` = `/homeadditions`). Every unique page has a unique title.
- Pattern is consistent and keyword-first ("Framing Contractor <City> AZ | Residential & Commercial Experts"). City pages differ only by city name, which is acceptable but formulaic.
- Note `/renovation` title says "Renovation Framing Tucson AZ | Home Additions & Remodels", overlapping the `/homeadditions` target ("Home Addition Framing Tucson AZ"): mild cannibalisation.
- Brand name appears only on /about, /privacy, /terms. Homepage title has no brand; add "Prestige Carpentry" to the homepage title.

## Meta descriptions
- Present on 24/24, all within 132 to 156 characters (within the 120-160 display guideline). No missing or over-long descriptions.
- Duplicates only for the same three URL pairs. Unique pages all unique.
- Homepage description includes "ROC 362618" and "Licensed, bonded & insured", which are claims from the site (licence number not independently verified, TO CONFIRM against AZ ROC).
- Descriptions end without an explicit call to action on city pages; add the phone number or "Free estimate".

## H1 and heading structure
- Homepage (`/` and `/home`): 3 H1s. Real H1 "Expert Structural Framing based in Tucson AZ", plus "Get a Free Estimate" and "We respond quickly", which are styled form/CTA text from a shared estimate block marked H1 in the builder (raw and rendered HTML agree).
- `/contact`: 3 H1s: "Request Estimate", "Get a Free Estimate", "We respond quickly" (same shared block). Intended H1 is "Request Estimate"; the title says "Request a Framing Estimate Tucson AZ", so the H1 lacks the keyword.
- `/sahuarita`: 0 H1. The hero heading "Framing Contractor in Sahuarita, AZ" is an `<h2>` (raw HTML confirmed; its 5 H2s start with that one). Change it to Heading 1 in the GHL element. All other city pages use an H1 of the form "Framing Contractor in <City>, AZ".
- 20 of 24 URLs have exactly one H1 (the 4 exceptions: `/`, `/home`, `/contact`, `/sahuarita`). Heading-level skips on `/`, `/CustomHomeFraming`, `/FrequentlyAskedQuestions` (page_checks, 4 URLs including `/home`).
- H2 reuse: "Testimonials" and "Ready to Start Your Project?" appear on 22 pages each; generic H2s add no keyword value. Make the CTA H2 contextual ("Get a Free Framing Estimate in Vail").
- Fix in GHL: select the heading element, set the heading tag (H1/H2/H3 selector in the Typography settings of the Heading/Rich text element; exact UI TO CONFIRM). For the shared estimate block change "Get a Free Estimate" and "We respond quickly" to H2/H3 or paragraph, and check whether the block is a global/saved section so the fix applies to all pages at once.

## Content and keyword usage
- Word counts (rendered): 493 (/contact) to 1,074 (home); service pages 526 to 572, city pages 609 to 708. None under 300 words. Legal pages 509 to 834.
- City pages (Marana, Vail, Tubac, Nogales, Green Valley, Rio Rico, Benson, Sahuarita, Phoenix Valley, Tucson) share a template; a sample comparison of Vail vs Tubac text (first 6,000 characters) scored about 0.85 similarity. Risk of doorway-like thin localisation: add genuinely local content (neighbourhood projects, permitting authority, local photos). Not measured beyond that sample.
- Phone/NAP inconsistency (two numbers) affects on-page trust; see technical.md item 13.

## Meta keywords / og:keywords
Every page carries both `<meta name="keywords">` and `<meta property="og:keywords">` with 10 comma-separated phrases (e.g. home: "structural framing Tucson AZ, framing contractor Tucson Arizona, ... home builders Tucson AZ"). Google ignores meta keywords and `og:keywords` is not a defined Open Graph property. No ranking benefit and a minor signal of keyword stuffing to competitors, who can read it. Also `og:author` is used for the company name. Recommendation: remove both keyword fields if GHL lets you blank them (SEO & Meta Tags > Keywords, TO CONFIRM); no harm in leaving them, so this is Low priority. Also check that `og:image` is a proper 1200x630 image (not measured).

## Images and alt text
- No images missing the alt attribute, but 4 on home and every inner page have empty alt (3 per page on most pages; the first hero/logo image is decorative-empty on 24/24). `/OurProjects` has 23 images; alt text is formulaic ("Custom Luxury Residence 4", "Retail Space Build-Out 1"), with duplicate alts ("Custom Luxury Residence 4" and "6" each used twice) and 3 empties. Homepage alts "Custom luxury residence framing photo 1..4" are repeated on identical images (the same file `69bab6e8dac58449bbc7db50.jpeg` appears with 3 different alts).
- Replace with descriptive alts including location where true (e.g. "Wood-framed second-story addition in Tucson"). Do not claim project details not confirmed by the owner (TO CONFIRM).

## Anchor text and internal links
- Nav anchors are descriptive keyword text ("Custom Homes Framing", "Commercial Framing", "Tucson", "Marana", ...). Every page links to every other page (76 incoming link instances per core page), which is a healthy structure.
- Weak anchors: four homepage service tiles use "Learn More" (generic-anchor-text, 2 URLs) and three links use the raw URL "https://prestigeazcarpentry.com/home" as anchor text. The Facebook icon link has no label (24/24).
- Link targets inconsistent: nav/home logo to `/home` (122 links) rather than `/`; tiles to `/Renovation` and `/HomeAdditions` (28 each) rather than the lowercase pages (50 each).
- Service-to-city cross links and links between city pages exist only via global nav. Add contextual links from the service pages to relevant projects and from city pages to services.
- Only 2 external links (Google Maps short link, Facebook profile).

## Other on-page elements
- lang="en", viewport, charset present everywhere; Open Graph and Twitter card tags on every page, og:title/description mirror title/description; og:image present.
- No hreflang (not needed).
- Schema: LocalBusiness JSON-LD on 18 pages; none on 6 (about, OurProjects, contact, FAQ, privacy, terms). FAQ page has 741 words but no FAQPage schema (not evaluated further here).

## Prioritised on-page actions
1. High: /sahuarita missing H1; /contact and home extra H1s (shared estimate block).
2. Medium: shorten the 10 titles over 60 chars; add brand to the homepage title; differentiate `/renovation` vs `/homeadditions` titles.
3. Medium: remove duplicate pages (shared with technical item 5); fix link targets and "Learn More" anchors.
4. Medium: rewrite alt text on /OurProjects and homepage; localise the city-page template.
5. Low: remove meta keywords/og:keywords; contextual H2s instead of repeated "Testimonials" / "Ready to Start Your Project?".
