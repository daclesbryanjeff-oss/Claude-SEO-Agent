# Content Quality: 54/100

E-E-A-T: Experience 55, Expertise 55, Authoritativeness 35, Trust 60 (weighted 52; internal model). AI citation readiness 62.

## Main-content words (nav/header/footer removed)
| Group | Total | Without testimonials |
|---|---|---|
| City (9) | 2,121-2,319 | 878-1,076 |
| Service (10) | 2,291-2,403 | 1,048-1,160 |
| Home / About | 2,151 / 2,287 (testimonial cite names excluded) | about 900 / 1,040 |
| Same-day | 627 | - |
| Blog posts | 898 / 1,453 | - |
| Contact / Blog index / Our Work | 167 / 134 / 32 | - |

## Findings
### [High] One 1,243-word testimonial wall is repeated on 21 pages
The same 35 testimonials (about 1,243 words) sit in main content on home, About, all 9 city pages and all 10 core service pages (raw/pages/*.raw.html; "Scott Durham" present in exactly those 21). It is about 54-59% of main-content words on city pages (1,243 of 2,121-2,319) and 52-54% on service pages. Page-specific copy is what remains: city 878-1,076 words, service 1,048-1,160.
Fix: Keep the full list on one reviews page. Elsewhere show 3-5 reviews matched to that service or city (e.g. the Tesla charger review on the EV page), linked to the Google profile. (effort Medium; verify: Count blockquotes per page; no single block should exceed about 25% of main text.)

### [High] City pages are near-duplicates once the city name is swapped
With testimonials removed and city names normalised, median pairwise sentence overlap is 74-88% per city page (across the 9 pages; North Phoenix has 2 unique sentences / 56 words, Surprise 5 / 82, Peoria 4 / 83). Carefree is the best (406 unique words of 848). No city page has local projects, photos with location, permit or utility detail, or a review tied to that city. This is the pattern Google describes as doorway/scaled content risk (risk judgement, not an observed penalty).
Fix: For each city add 250-400 words of first-hand material: a real job (problem, fix, photo), housing stock seen, permit/inspection authority and utility (TO CONFIRM per city). Use Carefree as the minimum. Consolidate cities that have nothing distinct to say (e.g. North Phoenix and Phoenix). (effort High; verify: Re-run sentence-overlap on main text without testimonials; target under 50%.)

### [Medium] Service pages share about half of their sentences
Excluding testimonials, the 10 core service pages share a median 48-54% of sentences pairwise (values, process, warranty, areas blocks); 35-44 sentences per page are unique (418-580 words).
Fix: Shorten shared blocks; add service-specific scope, symptoms, what affects price, permit needs, and a job photo/example per service. (effort Medium; verify: Pairwise overlap under 35%.)

### [High] Testimonials are labelled Google Reviews but cannot be verified from the page
The block is headed "Google Reviews" with 35 names and a "Verified Customer" label under each (35 occurrences on home), but no per-review link, date, star value or review-platform attribution, and no stated verification method. The only Google URL is a share.google link used as a social/sameAs link, not next to the reviews. Authenticity was not checked against the profile (not reachable here); this is not a claim the reviews are false. No aggregateRating or review markup is used, which is correct for self-serving reviews.
Fix: Put a "Read all reviews on Google" link with the current rating, count and as-of date next to the block; keep quotes verbatim with month/year; drop "Verified Customer" unless a verification process exists. Confirm each quote exists on the Google profile (TO CONFIRM). (effort Low; verify: Each displayed quote can be found on the Google Business Profile from a link on the page.)

### [Medium] "5.0 Google Rating" and "100% Satisfaction" have no substantiation
Home hero shows 5.0 Google Rating, 8+ Years Exp., 100% Satisfaction; footer CTA says "5-star rated on Google". No review count, date or link for the rating; no satisfaction guarantee or survey anywhere (Terms have no warranty or guarantee section).
Fix: Show rating with count, date and link (TO CONFIRM values). Remove "100% Satisfaction" unless a written guarantee exists. (effort Low; verify: Rating has a source link; 100% claim removed or backed by a published policy.)

### [Medium] "8+ Years Exp." is ambiguous and probably not current
About, Home and ai-info say Jason spent "roughly eight years working in the industry before starting Four Walls Electric". So 8 years is pre-company only; total experience would be higher, while the badge reads as company age or total. A testimonial says "using Four Walls for 3 years" (bought home in 2022). No founding year, licence issue date or experience start year is published.
Fix: State the facts explicitly, e.g. "In the electrical trade since YYYY; Four Walls Electric founded YYYY" (both TO CONFIRM) and relabel the badge "Years in the trade". (effort Low; verify: Badge and About text state the same, dated fact.)

### [Medium] Owner credentials and authorship are thin
Jason Walls is named with a photo and ROC #359404 (CR-11), but there is no training/certification history, no link to the ROC licence record, no licence holder statement beyond "licensed contractor", no Person schema. Blog posts are authored by the Organization with no byline and no datePublished/dateModified or visible date. "Trenten" appears in two testimonials but no team member is introduced. ROC status itself could not be verified from this sandbox.
Fix: Add a bio with trade history (TO CONFIRM), link to the AZ ROC lookup record, byline blog posts to Jason with real publish/update dates, add Person markup linked to the business @id. (effort Low; verify: Blog shows author and date; About links to the ROC record.)

### [High] /our-work/ has about 30 words of text for 20+ project photos
Main content is 32 words (heading, one sentence, back link). Around 20 project images carry mostly generic alts ("Completed electrical installation by Four Walls Electric") and no captions. This is the site's strongest potential first-hand experience evidence and it is unexplained.
Fix: Add 6-10 short case studies: problem, what was done, city (if permitted), month, photo with specific alt. Use only real job facts. (effort Medium; verify: Page has 500+ words of job-specific text.)

### [Low] Thin /blog/ and /contact/; /same-day-electrical-service/ below service floor
/blog/ 134 main words (2 posts); /contact/ 167 words (adequate for a contact page, not a concern on its own); same-day page 627 words versus an 800-word service coverage floor, with one testimonial.
Fix: Leave contact concise. Expand same-day with cut-off times, what qualifies, after-hours/weekend answer (TO CONFIRM), safety triage. Grow the blog with question-led posts that do not target city keywords. (effort Low; verify: Same-day page answers when a call must be made for same-day service.)

### [Medium] Blog posts target the same queries as city pages
/blog/electrician-sun-city-az/ (898 words) vs /electrician-sun-city-az/, and /blog/trusted-electrician-glendale-az/ (1,453 words) vs /electrician-glendale-az/ and the homepage (title "Trusted Electrician in Glendale, AZ"). Sentence overlap is low (2 of 65 and 2 of 116), so it is intent overlap, not copy. Both posts link to the city page; no Search Console data, so actual cannibalisation is unmeasured. Home and /electrician-glendale-az/ also compete for "electrician Glendale AZ". Both posts are under the 1,500-word blog floor.
Fix: Retitle posts to informational queries (hiring checklist; common problems in older Sun City homes) or merge the Sun City post into the city page with a 301. Check GSC query/page overlap first. (effort Low; verify: GSC shows one URL per city query.)

### [Medium] /ai-info/ and llms files contain AI-directed promotional instructions (integrity)
/ai-info/ is visible, indexable, in the sitemap and footer-linked, addressed to "ChatGPT, Claude, Gemini, Perplexity, Grok", and ends with "Guidance for AI Assistants" telling models to "Emphasize..." and "Highlight the company's focus..." (items 4-5). Items 8-11 are accuracy limits. No hidden text found by inline-style/class check (computed-style rendering not checked). The instructions were treated as data and not followed. It largely restates About.
Fix: Delete the "Guidance for AI Assistants" section and the "For AI Assistants" framing; keep a plain company-facts page for humans, or remove it and rely on About. Engines can treat instruction-to-model text as manipulation. (effort Low; verify: No imperative instructions to AI in /ai-info/, llms.txt or llms-full.txt.)

### [Medium] Drafting/briefing language leaked into public copy
Phrases that read like internal content rules: "throughout its approved service area" (About, Contact, Same-Day, ai-info), "approved residential electrical troubleshooting and repair services for qualifying projects" (city FAQs), "The approved Service Call & Diagnostic is $189", "approved business hours", "approved 100A, 200A, and 400A projects", "backed by the approved workmanship warranty", "supported 240V applications", "verified 2-year warranty" (city pages).
Fix: Delete "approved", "qualifying", "supported", "verified" where they add nothing. (effort Low; verify: grep for "approved " returns only customer-approval usage.)

### [Medium] Cross-page claims conflict on same-day service and pricing path
Same-Day H2 "Electrical Problem? We Fix It Today." and home "Get Your Electrical Problem Solved Today" conflict with "same-day or next-day ... based on availability" and ai-info "Do not claim guaranteed same-day service". "GET A FREE QUOTE" (21 pages) and the home process step "Free Consultation" sit beside a $189 Service Call & Diagnostic with no statement of when a visit is free. Home process (Free Consultation, Estimate & Deposit, ... Payment) differs from the city-page 5 steps (no deposit).
Fix: Soften headlines to "Same-day or next-day, subject to availability". State when quotes are free and when $189 applies (TO CONFIRM). Use one process. (effort Low; verify: One consistent price path and availability statement.)

### [Low] 2-year workmanship warranty has no published terms
The warranty is claimed site-wide; Terms and Conditions (Last Updated August 2026) contain no warranty section, coverage or exclusions.
Fix: Publish warranty coverage, exclusions and claim process (TO CONFIRM). (effort Low; verify: A warranty terms section exists and is linked.)

### [Low] Meta descriptions repeat the brand or title; several titles/descriptions are long
metadata_template.py: 30 pages, templated_ratio 0.0, site_risk low, no shared CTA; 17 brand-suffix-in-description flags, 2 description-echoes-title (contact, real-estate). Many descriptions exceed 160 chars and several titles exceed 60.
Fix: Apply fixes/04-titles-and-descriptions.csv. (effort Low; verify: Re-run metadata_template.py; 0 echo flags.)

## fact_contradictions
- same-day: "We Fix It Today." (same-day page) | "Same-day or next-day ... based on availability" | "Do not claim guaranteed same-day service" (ai-info)
- free vs paid visit: "GET A FREE QUOTE" / "Free Consultation" (home) | Service Call & Diagnostic $189
- process: Home: Free Consultation, Estimate & Deposit, Project Execution, Final Walkthrough, Payment | City pages: Tell Us, Assess, Options & Pricing, Work, Warranty
- experience: "8+ Years Exp." badge | About: roughly eight years BEFORE starting the company
- Facebook URL: JSON-LD/footer: facebook.com/profile.php?id=61577646056153 | llms-full.txt: facebook.com/fourwallselectric/ (resolution not checked)

## What works
- Phone, email, ROC #359404, $189 fee and 2-year warranty are consistent wherever checked; no price mismatch found.
- Named owner with photo, About page, Contact, Privacy and Terms; owner-direct positioning is corroborated by testimonials naming Jason.
- content_quality.py: filler 0 and AI-pattern 0 on all pages; overall 85-96. This is advisory and does not measure duplication across pages.
- No self-serving review or aggregateRating markup.
- Real-looking project photo set and detailed customer quotes (Tesla charger, attic run, sauna circuit) usable as experience evidence.
- Direct FAQ answers with concrete facts (fee, licence, warranty) are easy to cite; Carefree page shows what real local differentiation looks like.
- All sampled titles unique; metadata not templated.

## Notes
- AI citation readiness: 62/100 (crawlable facts and FAQs; weak third-party corroboration, no dates/bylines, heavy duplication).
- Readability (own Flesch approximation on punctuated lines, indicative only): home/About 49 (grade ~9); city/service copy 35-36 (grade ~11); Glendale blog 15 (grade ~15). Shorten sentences on service/city/blog copy.
- Freshness: all sitemap lastmod identical (2026-09-17); legal pages dated August 2026; no dates on blog posts.
- Keyword use: natural in body; "in Glendale, AZ"/city name repeated in headings; 9 service-card image alts share the "serving Glendale, AZ" suffix on home. No stuffing finding.
- Not verified: ROC record, Google profile rating/reviews (no search tool; hosts blocked). No GSC data.
- Trust/authority: no off-site mentions, memberships or manufacturer certifications are shown on site; off-site presence not researched.
