# Content Quality findings: qolshomecare.com (2026-12-01)

Score: 64/100. E-E-A-T approx: Experience 55, Expertise 60, Authoritativeness 40, Trustworthiness 70.

## What works
- Consistent NAP-style facts: phone (623) 806-0751 on all pages; founding July 2012 identical in text and JSON-LD (foundingDate 2012-07); owner hours Mon-Thu 8-6 identical wherever stated
- Specific, credible owner bios (Kim Lewis 30 yrs/CNA/Mayo Clinic/Abrazo West/trained 150+ CNAs; Colleen Sbarboro-Lewis 25 yrs, CNA to Health Information Manager)
- Transparent pricing ($37-$46/hr) with arithmetic that checks out (12h x $37 = $444; 168h x $46 = $7,728; $444 x 52/12 = $1,924)
- Clear scope boundaries: repeated 'non-medical', no clinical monitoring, directs clinical questions to licensed providers
- Caregiver screening stated (background, sex-offender registry, APS check, HIPAA training, insured/bonded)
- content_quality.py: filler 0, AI-pattern ~0 on 28/29 pages, overall quality 82-95; no keyword stuffing
- metadata_template.py: site_risk low, templated_ratio 0, no shared CTA phrases; unique titles/descriptions on all 29 pages
- Helpful, honest rate disclaimers and 'estimator is not a final quote'

## Findings
### [High] No licensing/registration, review, or third-party trust evidence on a YMYL senior-care site
No license or registration number, no testimonials/ratings/review links, no association memberships appear in any of 29 extracted pages (greps for review/testimonial/rating terms return nothing outside advice text). Trust rests on owner bios and screening statements only. JSON-LD has no aggregateRating/sameAs.
- Recommendation: Add a visible trust block (footer + About) with business registration/license status as applicable in Arizona (TO CONFIRM with owner), insurance/bonding statement, Google Business Profile and genuine client review links/testimonials with consent, and any memberships. Add sameAs to Organization schema.
- Effort: Medium | Surface: Codebase/CMS
- Verify: Trust block present on home, about pages; no fabricated numbers.

### [High] Resource guides lack named author, medical/clinical reviewer, and publish/update dates
8 guides under /resources/ (267-411 words except cost estimator 707) have no byline, reviewer, or date; only /resources/ states 'Contact information reviewed October 20, 2026'. JSON-LD on guides is Organization+WebPage with no author/datePublished/dateModified. Health-adjacent advice (discharge, dementia, cardiac) is unattributed.
- Recommendation: Add byline (Kim Lewis / Colleen Sbarboro-Lewis, whose bios cite CNA experience), 'Last reviewed' date, and where clinical statements appear, a licensed reviewer (TO CONFIRM; do not invent). Add author/dateModified to schema.
- Effort: Medium | Surface: Codebase/CMS
- Verify: Each guide shows byline + date; schema has author, dateModified.

### [High] Thin service/specialty/guide pages below topical coverage floors
Service pages: companionship 430, personal care 434, same-day 451 words (floor 800); specialty: cardiac 413, Parkinson's/stroke 426, post-hospital 450 (alzheimers 710); how-it-works 314, join-our-team 267; guides 312-411 (floor 1,500 for blog posts); locations 487-638 (floor 500-600; goodyear 487, surprise 493 below). Word count is not a ranking factor; the issue is shallow topical coverage (no concrete day-in-the-life, task lists, sample schedules, caregiver-matching process detail, example scenarios).
- Recommendation: Prioritize expanding the 4 services and 3 thin specialty pages with first-hand specifics (typical visit tasks, how matching/oversight works, what is out of scope, local examples), then guides. Do not pad.
- Effort: High | Surface: Codebase/CMS
- Verify: Re-crawl word_count; confirm sections added with unique content.

### [Medium] Location pages share a boilerplate FAQ/CTA skeleton; Goodyear and Surprise are near-twins
Sentence-level Jaccard overlap: Goodyear vs Surprise 0.56, others 0.23-0.34. 5+ pages repeat identical rate/VA/reimbursement sentences (e.g. 'Care rates range from $37-$46 per hour...' on 5 pages). Differentiation is limited to city name, ZIP codes (Goodyear: 85338, 85395) and a map. Only 4 of 9 schema areaServed cities (Sun City, Peoria, Surprise, Goodyear) have pages; Sun City West, Avondale, Litchfield Park, Buckeye, Glendale have none, and the homepage lists Avondale in the hero.
- Recommendation: Rewrite Goodyear/Surprise with genuinely local content (local hospitals/facilities served, neighborhoods, community resources, actual caregiver/client experience). Either build pages for Avondale and Sun City West or reduce areaServed claims. Move repeated billing text to one shared page and link.
- Effort: Medium | Surface: Codebase/CMS
- Verify: Overlap <0.3 between location pages; areaServed matches pages.

### [Medium] Unsupported 'specialized memory care' claim vs non-medical positioning
Homepage card: 'Specialized memory care that prioritizes safety, routine, and dignity.' No page documents dementia-specific caregiver training or certification (grep for training/certification near dementia returns nothing); site elsewhere says 'non-medical' and 'does not provide clinical monitoring'. Risk of overclaiming in YMYL context.
- Recommendation: Either document the dementia training caregivers actually receive (TO CONFIRM) or change wording to 'non-medical dementia support'. Align with title tag wording.
- Effort: Low | Surface: Codebase/CMS
- Verify: Wording consistent across home and specialty page.

### [Medium] Limited first-hand experience content (no case studies, scenarios, caregiver profiles)
Experience signals exist only in owner bios (Kim: 30 yrs, CNA, Mayo Clinic/Abrazo West, trained 150+ CNAs; Colleen: 25 yrs, CNA to Health Information Manager). No client stories, caregiver bios, or named care-coordinator. Caregiver credentials (CNA status, dementia training, tenure) are not stated.
- Recommendation: Add anonymized, consented client stories, a caregiver quality section (screening steps already listed: background, sex-offender registry, APS check; HIPAA training), and caregiver profiles if staff agree.
- Effort: Medium | Surface: Codebase/CMS
- Verify: Case-study section on services/home pages.

### [Low] Repeated sitewide boilerplate; low per-page uniqueness in thin templates
32 sentences appear on 4+ pages; footer/CTA lines ('Let's talk about what would make life easier.' on 26 pages) are acceptable chrome but body-level billing/VA paragraphs repeat on 5 pages. content_quality.py: filler 0, AI-pattern 0-15 (meet-the-team 15), overall 82-95, no AI-typical filler. Not an AI-quality concern; the writing is plain and specific.
- Recommendation: Consolidate repeated billing paragraphs into a single billing section and link; keep CTA chrome.
- Effort: Low | Surface: Codebase/CMS
- Verify: Repeated-sentence count falls.

### [Medium] Metadata: short/generic titles and descriptions, and over-length titles
metadata_template.py: site_risk low, templated_ratio 0.0, no shared CTA flagged. But: 9 titles are 26-36 chars generic ('Our Story', 'Meet the Team', 'Get Care Now', 'Home Care FAQs'); 8 service/specialty titles end with a phone-number CTA description pattern; 7 titles are 62-82 chars (post-hospital 70, invisible-responsibilities 82); descriptions of family-caregiver-plan (53) and talking-with-parents (88) are too short.
- Recommendation: Apply rows in fixes/04-titles-and-descriptions.csv (18 pages).
- Effort: Low | Surface: Codebase/CMS
- Verify: Titles 40-60 chars; descriptions 110-155.

### [Low] Contact info consistent, but email is a free Gmail address and no street address/office disclosed
Phone (623) 806-0751 is identical on all pages (103 occurrences; other numbers are third-party resources). Owner hours Mon-Thu 8am-6pm AZ consistent across pages. Schema email qolsaz@gmail.com; site states 'QOLS has no customer-facing office'. Forms are processed via FormSubmit (third party). For a YMYL business, absence of business address/email domain lowers trust.
- Recommendation: Disclose mailing/registered business address if appropriate, use a domain email, and add privacy policy/terms links if not present (verify in technical audit).
- Effort: Low | Surface: Codebase/CMS
- Verify: Footer shows address/email, policy links.

## Notes
- Sub-scores (internal model, not Google's): Experience 55, Expertise 60, Authoritativeness 40, Trustworthiness 70 -> E-E-A-T weighted ~57.
- Cross-page fact consistency (fact_contradictions): none hard contradictions found. Soft inconsistencies: (1) homepage hero lists Avondale and schema lists 9 cities, but 'qols serves sun city, peoria, and surrounding west valley communities' repeated and only 4 city pages exist; (2) home says 'bonded', team page says 'insured and bonded through QOLS insurance' (compatible); (3) 'Specialized memory care' vs non-medical positioning; (4) 'Local owners... Colleen: 25 years in healthcare' and 'founded 2012' are compatible.
- fact_contradictions: []
- AI citation readiness ~55/100: concise answerable FAQ blocks and cost figures are good; no authors/dates, no sameAs, thin guides, no external citations to authoritative sources (resources page links to local agencies/phone numbers only).
- Readability: short plain sentences, consumer-friendly; content_quality information_density 0.5-1.0 (faq 0.50, alzheimers 0.51 lowest).
- Metadata template check: site_risk low; templated_ratio 0.0; shared_cta_phrases none (the 8 phone-number CTA suffixes were not flagged by the script but form a visible pattern).
- Method: text extracted from saved pages/*.html (nav/footer stripped); no live fetches; no browser sandbox warning arose. Word counts from crawl-summary.json. Reviews/ratings absence is based on page text only; GBP not checked (off-site).