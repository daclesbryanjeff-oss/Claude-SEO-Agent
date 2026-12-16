# Content Quality findings: prestigeazcarpentry.com (2026-12-16)

Method: saved corpus only (raw/crawl-summary.json, raw/pages/*.html). Main-body text extracted per page (nav/footer removed), then `content_quality.py` (file mode) and `metadata_template.py --pairs-file` run on all 24 URLs. No live fetches. content_quality.py is advisory, not an AI detector.

**Content Quality score: 52/100.** E-E-A-T (internal model): Experience 55, Expertise 60, Authoritativeness 35, Trust 45 -> ~48 weighted; plus decent metadata/readability pulls overall to 52.

## Deterministic metrics
- content_quality.py: every page scored 77-92 overall, filler 0, ai_pattern 0, no flags except /contact `thin-content` (258 body words). Scores are high because the scripts see clean, filler-free sentences; they do NOT capture the cross-page duplication below (cities share ~80% of text).
- Body words (excl. nav/footer): home 973, about 461, service pages 417-463, city pages 500-716, FAQ 632, contact 258. Note ~120 words of every page are the same testimonial + CTA block.
- metadata_template.py: site_risk **low**, templated_ratio 0.0, no shared CTA phrases; only `brand-suffix-in-description` flags on 9 pages (about, renovation/Renovation, 5 city pages, privacy, terms). BUT titles/descriptions across the 9 city pages share one skeleton ("Framing Contractor X AZ | Residential & Commercial Experts/ ... Licensed, bonded & insured. Free estimates available."), and 12 titles are 60-66 chars (truncation risk).

## Thin / templated city and service pages (High)
- 10 city pages: mean pairwise exact-sentence overlap 0.75, mean 5-gram shingle overlap 0.78; 70-87% of each city page's 5-grams appear on a sibling (Tucson 87%, Nogales/Benson 84%, Sahuarita lowest 70%). MaranaAZ vs NogalesAZ diff = only city name, one intro sentence reworded and 2 bullet items. No local content: no neighbourhoods, local codes/permits, climate/soil, named projects, local photos, or map.
- 4 service pages: mean sentence overlap 0.68, shingle 0.60; ~53-62% of each page's text also appears on a sibling (shared "Why choose", licence, testimonial, CTA blocks). Bodies are 417-463 words, below the 800-word service-page floor in this skill's model (a coverage floor, not a ranking factor). No process detail, timelines, pricing ranges, materials (engineered lumber, trusses), code/inspection content, or project photos on service pages. Only CustomHomeFraming carries a concrete fact (homes "6,500 to over 16,000 sq ft").
- Local-intent value is further undercut by the sitewide canonical to /contact (see technical audit): these pages are unlikely to be the indexed versions.

## Duplicate pages (High)
- /Renovation == /renovation, /HomeAdditions == /homeadditions, / == /home: byte-for-byte identical extracted text and identical title/description (home, Renovation and HomeAdditions share crawl `file`). Needs 301s to one canonical URL.

## E-E-A-T
- Experience (strength, under-evidenced): /OurProjects lists 6 projects with sq ft/units (6,200 sq ft Catalina Foothills; 34-unit multi-unit; 1,800 sq ft Vail addition; 6,500 sq ft Marana; Green Valley renovation; 12,000 sq ft retail), and 23 images with descriptive alt. But no dates, client/GC names, before/after, no process photos, no JSON-LD on that page. Homepage claims "500+ Structures Framed" with no source.
- Expertise: /about names Albert Silvain with career history (Superintendent at "KBI" and "Select Build") and a quote. No photo/credential detail, no ROC link, no bio on city/service pages, no Person schema. Homepage owner blurb is in first person; city pages are corporate "we".
- Authoritativeness: no third-party references, associations, press, or supplier/builder logos; reviews are on-site only (3 testimonials, identical on all 23 content pages, Google link "Check Us Out on Google"). No sitemap/llms.txt and FAQ has no FAQPage markup.
- Trust: licence ROC 362618 stated on nearly all pages (but see contradiction), licensed/bonded/insured claim without bond/insurer detail, address only in schema (footer shows just "Tucson, AZ"), email, phone, hours in footer. Privacy and Terms pages exist.
- Testimonial problem: first review says "We had **Do It All Contracting** complete a bathroom remodel"; it is a bathroom remodel (not framing) and names a different company, which reads as a borrowed or misattributed review, and it is also marked up as Review schema on the homepage (reviewer shown as "Allen P., Marketing Director"; the third reviewer is "Ashwin Santiago, CEO & Founder" in schema). The third testimonial (Kaden Scott) credits "Jerry" rather than Albert and has a missing verb ("Albert and his team the framing, drywall, and tile"). Commercial-TI and kitchen reviews are the strongest. Verify provenance of all three with the owner.

## Cross-page fact consistency (fact_contradictions)
1. **Licence number**: ROC **262618** in homepage hero (2 occurrences, both /home and /) vs ROC **362618** everywhere else (332 occurrences, schema, footer). Likely typo; verify against AZ ROC lookup (TO CONFIRM).
2. **Phone**: (520) 675 5151 (header, footer, schema, tel link) vs (520) **445-5824** (tel link of the "Call Now" button on all 23 pages). Visible number and click-to-call differ. TO CONFIRM which is correct/tracking number; NAP consistency issue for local SEO.
3. **Years of experience**: "20+ years" in homepage Custom Home Framing card vs "30+ years" / "three decades" everywhere else (18+ in terms is the SMS age limit, not a conflict). The 30+ claim itself is unverified (no founding year).
4. **Hours**: consistent: Mon-Fri 6am-6pm, Sat & Sun closed (footer 47x, contact page, schema Mon-Fri 06:00-18:00); only format differs. No conflict.
5. **Cities**: consistent across nav, schema areaServed and FAQ (10 areas incl. "Phoenix Valley"/"Greater Phoenix Valley" naming variance). About says "Tucson and throughout Arizona" while home says "Tucson and Southern Arizona". Tucson-based address vs Phoenix Valley page unsupported by any Phoenix project.
6. **Reviewer identity**: page "Allen P." vs schema "Allen P., Marketing Director"; page "Ashwin Santiago" vs schema "CEO & Founder". "Do It All Contracting" named in review vs business name Prestige Carpentry.
7. FAQ defects: "Do you offer custom home framing?" on /home answers with licence text; on /FrequentlyAskedQuestions the last two answers ("What makes Prestige Carpentry different?" and "Do you work with GCs?") are identical, so the differentiator question is unanswered. Meta description promises costs, timelines, materials; only timelines are touched.

## Readability
Clear, short, plain-English sentences; no filler/AI-phrase hits. Weaknesses: generic superlatives ("high-quality", "precision", "top framing contractor"), repetition of the same "Why Choose" four blocks, trailing duplicated CTA text, sahuarita has 0 H1, homepage and contact have 3 H1s (CTA text as H1). Homepage form labels leak into extracted text (form markup visible in body).

## AI citation readiness: ~35/100
Positives: crisp definitional FAQ sentence ("A framing contractor builds the structural framework..."), concrete project stats on /OurProjects, entity facts in schema. Negatives: empty llms.txt/robots.txt, no sitemap, no FAQPage/Person/Review-from-third-party signals, canonical to /contact hides most pages, no dates or authorship on any content, no original data (cost ranges, timelines, code facts).

## Freshness
No publication/updated dates, no blog or resources. Footer shows "© 2026". Nothing signals recent work (projects undated).

## Priorities
1. Fix ROC 262618 typo, reconcile phone numbers, 20+ vs 30+ (30 min each).
2. Remove or replace the "Do It All Contracting" testimonial; verify reviews; use per-page relevant testimonials.
3. 301 the three duplicate URL pairs.
4. Rewrite city pages with real local detail (named projects, local permits/jurisdiction, travel/service radius) or consolidate low-value ones (Benson, Rio Rico, Tubac, Nogales, Phoenix) into a single Service Areas page; do not add AI boilerplate.
5. Expand service pages: process, scope, materials, timelines, project examples with photos; add owner byline.
6. Add FAQPage content that is accurate (fix duplicated answers), dated projects, ROC lookup link, insurer/bond detail (TO CONFIRM).
7. Metadata: see fixes/04-titles-and-descriptions.csv (19 rewrites + 3 duplicate-URL notes).

## Limitations
No live render; widgets blocked in crawl (forms/chat did not load, not counted as defects). Licence validity, bond/insurance, 30+ years, 500+ structures, and project facts are UNVERIFIED claims and not checked against external registries.
