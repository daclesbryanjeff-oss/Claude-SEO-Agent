# Content quality and E-E-A-T: 41/100

Corpus: 23 rendered pages (raw/pages). Method: content_quality.py and metadata_template.py in file mode, sentence comparison, visual check of 31 home/gallery images.

## E-E-A-T (internal weighting)
| Factor | Score | Basis |
|---|---|---|
| Experience (20%) | 45 | Real project photos and owner story; no case studies or captions |
| Expertise (25%) | 40 | Degree and trade background stated; no licence class, certifications, team, or guides |
| Authoritativeness (25%) | 25 | BBB, Maps and social links only; no verified external recognition |
| Trustworthiness (30%) | 28 | Relabelled reviews, email mismatch, GPS in photos, unsupported numbers |
| Weighted | 34 | |

AI citation readiness: 35/100 (server-rendered, clear service headings; but FAQ answers absent from HTML, no facts such as prices or project data, duplicated city copy).

## Script metrics
| Page group | overall_quality | info density | flags |
|---|---|---|---|
| Home | 89 | 0.75 | none |
| About | 81 | 0.49 | AI-pattern 15 |
| Services (6) | 76-85 | 0.54-0.63 | bathroom filler 25 |
| Locations (8) | 79-83 | 0.51-0.66 | AI-pattern 15 |
| Thin hubs (/services, /locations, /gallery, /testimonials, /contact) | 84-91 | 0.75-1.0 | thin-content |
| Privacy, terms | 85, 93 | | none |

metadata_template.py (23 pages): templated 0, ratio 0.0, site_risk low, no shared CTA phrases. Secondary: brand suffix repeated in description (about, testimonials, bathroom, flooring, full-home, painting, kitchen); contact description echoes title. Exact duplicate titles/descriptions on 4 pages are not covered by the script.

## Cross-page fact consistency
- review attribution city: same 'Sarah & Mike T.' and 'David R.' quotes labelled as each of 8 cities (TO CONFIRM)
- Sarah & Mike T. quote text: location/schema quote | different quote on /testimonials (TO CONFIRM)
- email: info@riggscustom.com (text) | riggscustomrenovations@gmail.com (header href) (observed)
- experience: 15+ years (home) | 8 years project management (home, about) | started at age 15 (ambiguous, TO CONFIRM)
- business city: Chandler (site) | Tempe (BBB URL) (TO CONFIRM)
- Consistent: phone (480) 463-6651, ROC #359112, 2-year labor warranty, Mon-Fri 8-5.

## What works
- Phone, ROC #359112 and hours consistent across pages
- Named owner with a real first-person story and family photo
- Gallery contains real phone photography (camera EXIF), including in-progress work
- Service pages are well structured, specific on scope (e.g. Schluter-Kerdi in bathroom FAQ) and stay on topic
- content_quality.py: overall 76-93 across pages; low filler and repetition
- Server-rendered text; privacy and terms pages present, dated June 2026

## Findings
### [Critical] Same two testimonials reused on 8 city pages with the city relabelled
All 8 /locations/* pages show the identical quotes from 'Sarah & Mike T.' and 'David R.', each attributed to that page's city (e.g. pages/locations_gilbert.html 'Gilbert', locations_queen_creek.html 'Queen Creek'). /testimonials shows a different quote for 'Sarah & Mike T.' (Gilbert) and a 'David L.' (Chandler). The city attribution cannot be true on all 8 pages. This is a serious trust problem and, if any quote is not a real customer's, a legal risk under the FTC consumer review rule (16 CFR 465).
Fix: Remove the reused quotes from all location pages now. Publish only reviews you can source (Google, BBB, signed permission), with the real city, service, date and a link to the source. (effort Low; Codebase/CMS)
Verify: Each quote appears on at most one city page and traces to a named source record.

### [High] Location pages are one template with the city name swapped
With city names normalised, 100% of body sentences match across all 8 location pages (0 unique sentences of 49 per page; 71% match even without normalising). Includes claims such as 'historic neighborhood' for every city. Pattern matches scaled/doorway content.
Fix: Rebuild per the uniqueness plan in fixes/05; noindex or consolidate cities with no real project evidence. (effort High; Codebase/CMS)
Verify: Each indexed city page has local project photos, a sourced review and at least 40% unique sentences.

### [High] Visible email differs from the mailto target
Header link on each page displays info@riggscustom.com but its href is mailto:riggscustomrenovations@gmail.com (pages/home.html, contact.html; 46 gmail hrefs = 23 rendered + 23 raw files). Footer and JSON-LD use info@.
Fix: Point the header mailto to info@riggscustom.com (confirm that mailbox receives mail first). (effort Low; Codebase/CMS)
Verify: No 'gmail.com' string in any page's HTML.

### [High] Project photos on the live site carry GPS EXIF data
15 of 31 sampled home/gallery images served from vibe.filesafe.space contain EXIF GPS latitude (camera data: iPhone models, 2024-2026). This can disclose clients' home locations. Coordinates were not extracted into this report.
Fix: Strip EXIF (keep orientation applied to pixels), re-upload, replace URLs, delete the originals from the media library; check other pages' images too. (effort Low; Codebase/CMS)
Verify: exiftool -gps:all returns nothing for every live image.

### [High] Gallery and before/after sliders give weak or misleading project evidence
Gallery has 224 words, 19 tiles, no captions, city, scope or date; all alts read '<Category> Remodel'. Tiles 25 and 26 in sampling are byte-identical files; several others repeat the same shower/room. 'Living Space Before' and 'After' both show finished plank flooring; 'Bathroom Before' shows a newly tiled shower without glass; 'Full Home After' shows unpainted drywall. These read as progress shots rather than before/after.
Fix: Replace with true matched before/after pairs or relabel 'During / After'. Group photos into captioned project write-ups. Confirm every photo is Riggs' own work. (effort Medium; Codebase/CMS)
Verify: Every gallery project has city, scope, duration, and true before/after labels; no duplicates.

### [High] Headline trust numbers are unsubstantiated or ambiguous
Home claims '15+ Years Experience', 'Hundreds of Projects', '5.0 Rating' (no source or count); /testimonials says 'hundreds of satisfied homeowners' but shows 4. Home/About also say 8 years of project management and construction from age 15. These can all be true (personal experience since 15 vs company age) but the page does not say which. Note: the '18+' in Terms is the SMS user age requirement, not an experience claim.
Fix: TO CONFIRM each figure. State 'Tanner has worked in construction since age 15; company founded [YEAR]'. Link the rating to its source with review count or remove it. (effort Low; Codebase/CMS)
Verify: Each number on the site has a written source.

### [Medium] Reviews page is thin and unverifiable
290 words, 4 short quotes with initials only, no dates, source links or embedded Google/BBB reviews. Home 'What Homeowners Say' section rendered empty (possibly the blocked LeadConnector widget; not confirmed).
Fix: Show sourced reviews as server-rendered text with links to Google and BBB profiles. (effort Medium; Codebase/CMS)
Verify: /testimonials links each review to its source; home section shows text in raw HTML.

### [Medium] Self-serving Review markup on home and service pages
JSON-LD Review (rating 5) of the business by itself repeats the 'Sarah & Mike T.' quote, including on bathroom, flooring etc. pages, although it is about a kitchen. On service pages it is not visible in the body text. Not eligible for review rich results.
Fix: Remove Review nodes. (effort Low; Codebase/CMS)
Verify: No Review type in JSON-LD.

### [Medium] Absolute guarantees conflict with the stated 2-year warranty
Bathroom page: 'guarantees your shower will never leak or harbor hidden mold' (FAQ schema), 'completely leak-proof', 'built to last a lifetime', 'guaranteed waterproofing'. Home FAQ offers a 2-Year Labor Warranty. No warranty terms page exists.
Fix: Replace with the actual warranty terms and publish a warranty page (TO CONFIRM terms). (effort Low; Codebase/CMS)
Verify: Search for 'never leak' and 'lifetime' returns nothing.

### [Medium] FAQ answers missing from page HTML
Accordion answer containers are empty in server and rendered HTML (e.g. locations_gilbert.raw.html: empty role=region div). Location answers (permits, licensing) exist nowhere in the markup; service answers exist only in JSON-LD.
Fix: Render answers in the DOM (hidden with CSS is fine). (effort Medium; Codebase/CMS)
Verify: curl of the page contains the answer text outside JSON-LD.

### [Medium] Thin E-E-A-T on owner and company
About page tells a good story (ASU degree, started at 15) but names no ROC licence class, team or trade subcontractors, certifications, insurer, or specific past projects. No author/reviewer attribution elsewhere. No street address (acceptable for a service-area business) and BBB listing is under Tempe while site says Chandler.
Fix: Add the trust block in fixes/05; reconcile city on BBB. (effort Medium; Codebase/CMS)
Verify: About page lists licence class with ROC lookup link; BBB city matches.

### [Medium] No cost, process or decision content
23 pages contain no price ranges, step-by-step process, permit guidance or project case studies. Service pages (749-862 words incl. chrome) are generic and could describe any contractor; 'premier'/'leading' claims are unsupported.
Fix: Add process, timeline, cost-driver sections and 1 case study per service; drop 'leading'/'premier'. (effort High; Codebase/CMS)
Verify: Each service page links to a case study and has a process section.

### [Medium] Four pages reuse the homepage title and description
/services, /locations, /privacy-policy, /terms-and-conditions share the home title and description. metadata_template.py: site_risk low, templated_ratio 0.0 (it does not flag exact duplicates); contact description echoes its title.
Fix: Use the replacements in fixes/05. (effort Low; Codebase/CMS)
Verify: 23 unique titles and descriptions.

### [Low] Thin hub pages
content_quality.py flags thin-content: /locations (104 body tokens), /contact (129), /gallery (146), /services (164), /testimonials (207).
Fix: Add intro copy to /services, /locations, /gallery; contact is fine as is. (effort Low; Codebase/CMS)
Verify: Hubs have descriptive text per child link.

## Notes
- content_quality.py is advisory, not an AI detector. Only hits: 'transform your'/'elevate your'/'state-of-the-art', and 'when it comes to' on bathroom page.
- ROC record, BBB rating, Google reviews and off-site reputation were not verified (no search tool/blocked hosts).
- E-E-A-T weights are the skill's internal model, not Google's.
- The home review area may rely on a blocked widget.