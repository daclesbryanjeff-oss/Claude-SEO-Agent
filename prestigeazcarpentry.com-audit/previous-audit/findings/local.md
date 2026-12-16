# Local SEO findings: prestigeazcarpentry.com (2026-12-16)

**Score: 41/100** | Type: hybrid/SAB leaning (address only in schema, not visible) | Vertical: home services / construction (framing, carpentry)
Limits: no live GBP/BBB/Yelp/ROC/Houzz/Angi/Nextdoor/BuildZoom checks possible (maps.app.goo.gl, bbb.org not resolvable in this sandbox; WebSearch not available to this agent). No DataForSEO, so seo-maps (geo-grid, GBP audit, competitor radius) was NOT run. All off-site facts below are "not verified", not "absent".

| Dimension | Weight | Score |
|---|---|---|
| GBP signals | 25 | 10 |
| Reviews & reputation | 20 | 6 |
| Local on-page | 20 | 11 |
| NAP & citations | 15 | 6 |
| Local schema | 10 | 5 |
| Link/authority | 10 | 3 |

## NAP audit
| Source | Name | Phone | Address |
|---|---|---|---|
| Visible text (all pages) | Prestige Carpentry | (520) 675 5151 | NOT visible anywhere (only "Tucson, AZ" in footer; no 2920 / 85746 in rendered text) |
| tel: links | | `tel:(520) 675 5151`, `tel:+1 520-675-5151`, and on home only `tel: (520) 445-5824` (hero button) | |
| JSON-LD (LocalBusiness) | Prestige Carpentry | +1-520-675-5151 (home) / (520) 675 5151 (city pages) | 2920 W Avenida de Las Flores, Tucson AZ 85746 |
- Second phone (520) 445-5824 appears only as a hero CTA tel: link on home (2 occurrences in raw HTML); it is in neither schema nor visible text. Which number is on the GBP is unknown. Fix: one number everywhere, same format.
- Phone formatting is inconsistent: "(520) 675 5151", "+1 520-675-5151", "+1-520-675-5151", and `tel: (520) 445-5824` (space after colon, malformed).
- Licence number conflict: the home page hero text shows "ROC 262618" (4 raw occurrences) while every other place says ROC 362618 (schema identifier, FAQ, footer). One is a typo; trust-critical on a licence-driven trade. Confirm against the AZ ROC lookup (TO CONFIRM which is correct; page body overwhelmingly uses 362618).
- Address hidden: with a home-based/SAB profile, hiding the address is legitimate, but then schema should omit the street address or the GBP should be set to hide address. A schema-only street address that is not shown to users is a mismatch risk (Google guidance: structured data should reflect visible content). Decision needed: if the address is a residence, remove it from schema and use areaServed; if it is a shop, show it.
- Name: "Prestige Carpentry" consistent on site; testimonial names "Do It All Contracting" (see below). Domain says "prestigeaz carpentry".

## GBP signals
- Detected: link to https://maps.app.goo.gl/SUv18etJPYNdkVje8 (home, shortlink "Check Us Out on Google" button; also in external_links). Facebook link is a profile.php?id=61586205973539 (new/unvanity profile).
- Missing on site: no Maps embed, no GBP review widget, no directions link, no visible address, no sameAs in schema, no `hasMap`/`geo`.
- Not verifiable: listing existence, primary category (Whitespark #1 factor; candidates: "Framing contractor" / "Carpenter" / "General contractor" , TO CONFIRM), review count/rating, review velocity/response, photos, posts, service areas, hours match (schema Mon-Fri 06:00-18:00 only; no weekend, no closed state).
- Shortlink (not a place URL/CID) cannot be resolved here; ask owner for GBP export or manager access.

## Reviews and reputation
- On-site: 3 testimonials (identical block on nearly every page, 5 stars each, hard-coded). No dates, no source, no link to Google/other platform. Review authors in schema are "Allen P., Marketing Director" and "Ashwin Santiago, CEO & Founder".
- Testimonial 1 reads "We had **Do It All Contracting** complete a bathroom remodel" and is attributed in schema (itemReviewed) to Prestige Carpentry. Reads as another company's review, a bathroom remodel (outside the framing positioning), and the third testimonial mentions "Jerry" while praising Albert. Credibility and possible policy risk: reviews must be about the business, and a fabricated or mis-assigned review is a misrepresentation issue. Confirm origin (Albert's previous trade name? TO CONFIRM) and either explain ("Albert, now Prestige Carpentry, formerly Do It All Contracting") or replace.
- Self-serving review markup: Review/aggregateRating (ratingValue 5, reviewCount 3) on /CustomHomeFraming, /renovation, /Renovation, /VailAZ, /RioRicOAZ is first-party for LocalBusiness; Google does not show stars for self-serving LocalBusiness/Organization reviews and it is a manual-action risk if it misrepresents. aggregateRating on only some pages is inconsistent and based on 3 on-site testimonials, not an independent platform.
- No real review velocity, response rate, or platform-wide data observable.

## Citations (Tier 1 and trade-specific) - NOT VERIFIED
Could not query: AZ ROC licence lookup (roc.az.gov), BBB, Yelp, Houzz, Angi, HomeAdvisor, Nextdoor, BuildZoom, Facebook. Only observed citation-like asset: a Facebook profile link. Recommendation: confirm ROC page lists the same business name, phone, address; claim Yelp, BBB, Houzz, Nextdoor, BuildZoom, Angi/HomeAdvisor (the lead-fee models may not suit B2B framing; BuildZoom and ROC are auto-populated by licence data); use identical NAP. The site claims "licensed, bonded, insured": show the ROC link and bond/insurance details.

## Local schema
- Present: LocalBusiness with name, telephone, email, address (full), openingHoursSpecification, image, logo, areaServed, description; on city pages also Organization with ContactPoint and an `identifier` ROC PropertyValue (good). Two city pages (Marana, Rio Rico) include HomeAndConstructionBusiness.
- Issues: (1) generic `LocalBusiness` instead of a specific subtype; use `HomeAndConstructionBusiness` or `GeneralContractor`; "Carpenter" is not a schema type (flag). (2) No `url`, no `geo` (5-decimal), no `sameAs` (GBP, Facebook), no `hasMap`, no `priceRange`, no `@id`, so LocalBusiness and Organization on the same page are unlinked entities. (3) areaServed is strings, not City/AdministrativeArea with names; includes "Arizona" and "Phoenix Valley". (4) 7 pages with no JSON-LD: /about, /OurProjects, /contact, /FAQ, /privacy, /terms (FAQ has no FAQPage markup; page content also lacks it). (5) Telephone format differs between home (+1-520-675-5151) and city pages. (6) Opening hours Mon-Fri only: confirm. (7) Self-serving review markup (above).

## City/location pages (10 pages: Tucson, Marana, Tubac, Nogales, Vail, Green Valley, Rio Rico, Benson, Sahuarita, GreaterPhoenixValley; 609-708 words each incl. shared chrome)
- Uniqueness: after swapping the city name, 13-16 of ~20-23 substantial text lines per page are identical to another city page ("Why Choose Our Framing Services in X?", "30+ years" paragraphs, word-of-mouth, organized job sites, same 3 testimonials). Only the H1/intro and city name differ. Fails the doorway swap test: no local projects, neighborhoods, permit authority (Pima County / town of Marana, Sahuarita building depts), climate/soil/construction specifics, local reviews, maps, or photos.
- Doorway risk: Medium-High as built; all 10 pages also canonicalize to /contact (or /about), so Google is told they are duplicates of the contact page. Practically none will rank for the city terms.
- /GreaterPhoenixValley: Tucson to Phoenix is roughly 110 miles (approx., not measured here). The page itself says "select projects" for builders/developers, naming Phoenix, Mesa, Chandler, Scottsdale. Credible as a "we travel for large framing jobs" statement only if backed by named Phoenix projects; today it has none and the shared 3 testimonials, so it reads as a doorway page. It also conflicts with the Tucson-address proximity signal and dilutes relevance. Recommend: either add evidence (projects, builders) and keep it as a "Phoenix-area builder framing" page, or consolidate. Do not list Phoenix as a GBP service area unless real.
- Naming/URLs: inconsistent CamelCase and case-duplicates (/Renovation vs /renovation, /HomeAdditions vs /homeadditions), "RioRicOAZ" (extra O), "FramingContractorinBensonAZ" (keyword string vs other pattern), "sahuarita" lowercase with 0 H1, "GreaterPhoenixValley" without AZ. Suggest lowercase hyphenated: /framing-contractor-tucson-az/, etc. with 301s.
- Service pages (custom homes, commercial, renovation, additions) exist (Whitespark: dedicated service pages = #1 local organic factor) but also canonical to /contact and content is ~530 words with the same testimonials.
- Internal linking: city pages are reachable from home "Service Areas" (verify depth with internal_link_edges; depth field unreliable).

## Canonical bug: local impact
Because almost every page canonicalizes to /contact (and /contact to /about, /about to /contact, Marana to /about), Google is told that the home, service, and all 10 city pages are duplicates of the contact page. Local landing pages (the main local organic asset) and the GBP website URL's landing page may be dropped from the index or consolidated. Highest priority; it is the root cause that nullifies all location pages.

## What works
Consistent brand name; valid LocalBusiness/ContactPoint JSON-LD with full postal address and hours; ROC identifier in schema; service-area pages exist for 10 locations; city-specific title tags and H1s (except /sahuarita missing H1); visible ROC number and licensed/bonded/insured claim; GBP shortlink and Facebook link present; owner named (E-E-A-T).

## Top 10 actions
1. Critical: Fix canonical on every page to self-reference (home, services, 10 city pages). Add a sitemap.
2. Critical: Resolve the "Do It All Contracting" testimonial (verify, clarify, or replace with genuine, attributable reviews) and remove self-serving aggregateRating/Review markup.
3. High: Fix the ROC 262618 vs 362618 conflict on the home hero; verify against ROC lookup.
4. High: Single phone number (decide 675-5151 vs 445-5824), same format in text, tel:, schema, GBP, citations; fix malformed tel links.
5. High: Decide address policy: show 2920 W Avenida de Las Flores (with Maps embed) or remove it from schema and mark GBP as SAB; keep consistent with GBP.
6. High: Audit the GBP (owner access): primary category, secondary categories, service areas (Southern Arizona, not Phoenix), hours, photos, reviews, posts, website URL; add Google review widget and a review request process.
7. High: Rewrite city pages with unique local content (real projects, photos, local permitting, testimonials with location). Decide the fate of /GreaterPhoenixValley.
8. Medium: Upgrade schema: HomeAndConstructionBusiness/GeneralContractor, @id, url, geo, sameAs, hasMap, structured areaServed; add schema to about/contact/FAQ (FAQPage if applicable).
9. Medium: Build/verify citations (ROC, BBB, Yelp, Houzz, Nextdoor, BuildZoom, Angi, chamber/trade associations); same NAP and licence.
10. Low: Clean URL naming (lowercase, hyphenated, 301s, no case duplicates); fix H1 on /sahuarita and 3 H1s on home/contact.

Proximity (about 55% of ranking variance per Search Atlas) is outside control; an address in 85746 (northwest Tucson) is far from Phoenix, Nogales, Benson.
