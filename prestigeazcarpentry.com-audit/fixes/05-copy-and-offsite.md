# Copy and off-site fixes (GEO)

Only facts observed on the site are used; everything else is TO CONFIRM.

## Off-site (Off-Site Accounts)
1. Google Business Profile (https://maps.app.goo.gl/SUv18etJPYNdkVje8): TO CONFIRM it is claimed/verified; set name "Prestige Carpentry", website https://prestigeazcarpentry.com/, one primary phone (TO CONFIRM which of 520-675-5151 / 520-445-5824), address 2920 W Avenida de Las Flores, Tucson AZ 85746 (or service-area business with address hidden - TO CONFIRM), hours matching site.
2. Facebook (profile.php?id=61586205973539): set vanity URL, same name/phone/address/website, link to site.
3. AZ ROC: TO CONFIRM licence 362618 shows "Prestige Carpentry"/Albert Silvain, active status, classification; display exactly the licensee name on site.
4. Create/claim BBB, Yelp, Houzz, Angi, Nextdoor Business with identical NAP; none were found by search on 2026-12-16.
5. TO CONFIRM relationship of "Do It All Contracting" (former name / DBA / previous company). If related, state it plainly ("formerly Do It All Contracting") on /about and GBP; if not, replace the testimonial or get the reviewer to confirm.

## Site copy / schema (Codebase/CMS)
- One primary phone everywhere (schema telephone, header tel link, homepage tel link, footer, GBP).
- Align openingHoursSpecification with GBP hours (schema currently Mon-Fri 06:00-18:00).
- Add `sameAs` to LocalBusiness: GBP, Facebook, and each directory profile once live.
- Add Person schema for Albert Silvain on /about (jobTitle Owner; knowsAbout framing); FAQPage JSON-LD on /FrequentlyAskedQuestions mirroring visible Q&A.
- Review markup: remove self-serving Review JSON-LD or keep only reviews that name Prestige Carpentry; fix the Do It All Contracting review.
- City pages: replace templated paragraphs with unique, verifiable specifics (real project type, year, jurisdiction permit office) - each TO CONFIRM with owner. Opening sentence pattern: "Prestige Carpentry (ROC 362618, TO CONFIRM) frames custom homes, commercial buildings, renovations and additions in <city>, AZ."
- Support "30+ years", "34-unit multifamily", "6,200 sq ft Catalina Foothills" with project names/dates/photos (TO CONFIRM).
- Headings: one H1 per page (homepage, /contact have 3; /sahuarita has 0).
- robots.txt: add `Sitemap: https://prestigeazcarpentry.com/sitemap.xml` after generating the sitemap. Optional llms.txt: plain factual business summary and key URLs only; no instructions to AI systems.
