# Content Quality findings
Score: 48/100. Pages: home 359 words, about 297, carpet 298, floor 338, reviews 175 (all below topical floors).

## What works
- Consistent phone (801) 674-9509, email and hours across all 5 pages and footer
- Clear 'family-owned and operated' positioning and Sandy, UT focus
- Unique titles and descriptions per page; no templated metadata (metadata_template.py site_risk none/low)
- content_quality.py: 0 filler, 0 AI-pattern hits on all 5 pages (advisory only)
- Clear service taxonomy in nav and obvious Call / Chat / Book Online CTAs

## Findings
### [High] Claimed 24-hour service contradicts posted hours
/carpet-cleaning says '24HR Water Damage Carpet Cleanup' and 'available around the clock'; footer and schema state Mon-Fri 10:00-4:00, Sat-Sun Closed. No emergency phone/after-hours instructions.
Fix: State how emergency calls are handled (TO CONFIRM with owner) or remove '24HR/around the clock'. Add after-hours line to footer/service section. (effort Low)

### [High] Reviews page has no review text in the rendered corpus
/reviews = 175 words: H1 'Read Our Customer Reviews' plus footer; no testimonial text, ratings or names. Reviews likely load via a Housecall Pro widget (host api.housecallpro.com was blocked during render), so absence may be a sandbox artefact. Page source also contains the widget error string 'Reviews widget cannot find linked organization'.
Fix: Check the live page in a browser. If widget fails, add static quotes (with permission) plus links to Google/Yelp/Facebook profiles; add Review/AggregateRating markup only if ratings are real and visible. (effort Low)

### [High] Thin, anchor-only service coverage
Each sub-service is one 40-90 word paragraph on /carpet-cleaning (298 words, 7 services) and /floor-and-vent-cleaning (338 words, 3 services). Header menu items (Stain Removal, Odor Elimination, etc.) appear to be in-page anchors, not their own pages. No process steps, what is included, equipment, drying time, pet/kid safety, or before/after proof. Copy is generic ('advanced techniques', 'professional-grade products') with no named methods.
Fix: Expand each sub-service to 300-500 words of specific content (see fixes/05-copy-and-offsite.md outlines); consider dedicated pages for water damage/flood, air duct and dryer vent, tile and grout, hardwood. Sub-pages need unique titles/H1s. (effort High)

### [High] No pricing approach, estimate process, or FAQs
No page mentions price, estimate, minimum, free quote, payment methods, or booking steps beyond 'Book Online'. No FAQ content on any page.
Fix: Add 'How pricing works' block and FAQ per service (questions in fixes file; answers TO CONFIRM). (effort Medium)

### [High] Weak E-E-A-T: no named owner, no credentials, empty License field
About page (297 words) says 'family-owned and operated' and 'for nearly a decade' (undated, no founding year) but names no owner, no photo, no bio. Footer shows 'License #' with no number on all pages. Terms IICRC, licensed, insured, certified, bonded appear nowhere in the corpus. Only contact email is yahoo.com. 'Our Mission' heading on About is empty.
Fix: Add owner name/photo/bio, years in business (specific year), license number if one applies (else remove the empty 'License #' label), certifications and insurance only if true (TO CONFIRM). Consider a domain-based email. (effort Medium)

### [Medium] Broken Floor & Vent link and empty gallery anchors
Homepage 'Floor & Vent Cleaning' links to /house-cleaning (404). 'See our work' gallery has 13 links with text 'Button' and no captions, so photos have no context (job type, location, before/after).
Fix: Repoint link to /floor-and-vent-cleaning; caption gallery images with service and neighborhood. (effort Low)

### [Medium] Typos and copy defects
Title 'Flloor and Vent Cleaning Services | Extra Touch'; homepage H2 'All your Carpet Cleaning n  eeds' (stray space, split word); duplicated 'Tile & Grout Cleaning' tile in homepage service grid; homepage hero says 'Extra Touch Carpet Cleaning sets a new standard' (superlative, no proof); floor page closing says 'professional house cleaning service' (service not offered, matches stale /house-cleaning URL); 'addressing the aftermath of this year's holiday party' is date-bound seasonal copy; 'Flood Restoration' and 'Water Damage Carpet Clean' overlap in nav.
Fix: Fix typos, remove duplicate tile, replace 'house cleaning' wording, de-season copy. (effort Low)

### [Medium] Business name and positioning inconsistent
Name appears as 'Extra Touch Cleaning Specialist' (footer, schema, H2), 'Extra Touch Cleaning' (home title), 'Extra Touch Carpet Cleaning' (home and carpet body), 'Extra Touch Carpet Cleaning Specialist' (carpet CTA), and 'Extra Touch'. Home title says 'Clean Home' / 'house cleaning' framing while services are carpet/floor/vent. H1 differs from H2 focus ('Discover the Extra Touch Difference' vs Carpet Cleaning in Sandy, UT).
Fix: Choose one legal/brand name (TO CONFIRM) and use it for title, H1 supporting text, schema name, footer, and off-site profiles; reserve 'Extra Touch' as short form only. (effort Low)

### [Medium] Service-area content is a bare list
Homepage lists 12 areas (Sandy, Draper, Midvale, Cottonwood Heights, White City, Union, Alta, Willow Creek, Granite, Bell Canyon, Little Cottonwood, Eastridge) as plain items; no per-area copy, no link, no travel/limits statement. About says homes 'in Sandy, UT'. The list includes Alta, a ski-town area, and Little Cottonwood which is a canyon; confirm these are real service areas.
Fix: Confirm area list; add a service-area page or section for the main cities with specific services and local detail; keep the list consistent on About and in schema areaServed. (effort Medium)

### [Low] Duplicate H1 and thin CTA variety
/carpet-cleaning and /floor-and-vent-cleaning each have 2 H1s (page H1 + 'Experience the Extra Touch'). Every section ends in an identical 'Book Online' button; no inline phone CTA beside services.
Fix: Demote second H1 to H2; vary CTAs ('Get a carpet cleaning quote', 'Call (801) 674-9509'). (effort Low)

### [Low] Freshness signals absent
No dates, no blog/news, no seasonal content; sitemap lastmod 2024-09-11 / 2024-12-11, over a year old at audit date 2026-12-21. 'Nearly a decade' has no anchor year.
Fix: Add occasional updates (seasonal tips, project posts) and a dated, specific tenure statement. (effort Medium)

### [Low] Metadata: low-key issues, no bulk templating
metadata_template.py: no templated metadata, no shared CTA; only /floor-and-vent-cleaning flagged brand-suffix-in-description (low). Home title and description have no service or city; home description lacks closing punctuation.
Fix: Rewrite per fixes file; candidate titles below. (effort Low)

## Notes
- content_quality.py overall_quality: home 92, about 91, carpet 91, floor 91, reviews 87 (flags repetitive, thin-content). Advisory only; it does not measure specificity or E-E-A-T.
- Word counts (rendered): home 359, about 297, carpet 298, floor 338, reviews 175 vs floors: homepage 500, service 800.
- E-E-A-T estimate: Experience 40, Expertise 35, Authoritativeness 30, Trustworthiness 50 (contact/hours/HSTS present; no names, licences, visible reviews). Internal model, not Google's.
- AI citation readiness about 30/100: no Q&A, no specifics, no dates, no named entity/author.
- fact_contradictions: (1) '24HR/around the clock' vs Mon-Fri 10-4; (2) business-name variants; (3) 'house cleaning' wording vs carpet/floor/vent services and /house-cleaning 404; (4) 'License #' label with no value. Phone, email, hours consistent on every page.
- Reviews content and booking widgets were blocked in the sandbox render; reviews-missing finding needs live verification.
- No browser sandbox warning was observed; no fetches were made by this agent (file-mode only).

## Candidate titles/descriptions (all TO CONFIRM against brand name)
| URL | Proposed title | Proposed description |
|---|---|---|
| / | Carpet, Tile & Vent Cleaning in Sandy, UT | Extra Touch Cleaning Specialist: family-owned carpet cleaning, floor and vent cleaning in Sandy, UT. Call (801) 674-9509 or book online. |
| /carpet-cleaning | Carpet Cleaning in Sandy, UT | Deep cleaning, stain and odor removal, protection, water damage cleanup, and carpet stretching in Sandy, UT. Book online. |
| /floor-and-vent-cleaning | Floor and Vent Cleaning in Sandy, UT | Air duct and dryer vent, tile and grout, and hardwood floor cleaning in Sandy, UT. Call (801) 674-9509. |
