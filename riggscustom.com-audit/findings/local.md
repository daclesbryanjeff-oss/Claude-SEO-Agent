# Local SEO findings: riggscustom.com (audit 2026-12-29)

**Score: 42/100** (low confidence on off-site items). Service-area business; home remodeling.

| Dimension | Weight | Score |
|---|---|---|
| GBP signals | 25% | 40 |
| Reviews and reputation | 20% | 30 |
| Local on-page | 20% | 40 |
| NAP and citations | 15% | 60 |
| Local schema | 10% | 55 |
| Links and authority | 10% | 35 |

## NAP comparison
| Source | Name | Phone | Email | Address |
|---|---|---|---|---|
| Visible header/footer | Riggs Custom Renovations (LLC in footer) | (480) 463-6651 | shows info@; one link mails gmail | none in header; terms says Chandler, AZ |
| Home/service JSON-LD | ...LLC | same | info@ | Chandler, AZ (no street) |
| Location JSON-LD | without LLC | same | info@ (Organization only) | Chandler, AZ |
| BBB (URL only) | riggs-custom-renovations-llc | unverified | unverified | Tempe path |

## GBP checklist
- Detected: Maps short link; Google logo with '5.0 RATING'; review widget iframe on home (content unverified); photos on site.
- Missing or unverified: Maps embed, place ID, review link, posts, category, rating, count, service areas.

## Reviews
4 undated on-site testimonials (/testimonials); 2 others/relabelled on location pages. Rating, count, velocity, response rate: not measured.

## Citations
BBB linked (Tempe, content unverified); Facebook and Instagram linked. Yelp, Houzz, Angi, Nextdoor, Apple, Bing: unverified.

## Location pages
8 pages, 100% identical after city swap; all canonicalized to home; fail the swap test.

## What works
- Phone (480) 463-6651 is consistent in visible HTML (tel: links) and schema on all pages.
- ROC #359112 shown consistently in header and footer.
- Contact page lists all 8 service cities and Mon-Fri 8-5 hours matching schema.
- 6 dedicated service pages with Service schema and self-canonicals.
- Every location page has many internal links (48 edges each in internal_link_edges) and a unique title.
- Owner story with named founder; before/after imagery.

## Findings (priority order)

1. **[Critical] Same two testimonials attributed to all 8 cities** (Low, Codebase/CMS)
   - Evidence: All 8 /locations/* pages show the identical 'Sarah & Mike T.' and 'David R.' quotes, each labelled with that page's city (raw/pages/locations_*.html). /testimonials places Sarah & Mike T. in Gilbert and lists a 'David L.' (Chandler), not 'David R.'. The city attributions cannot all be accurate; risk of misleading-endorsement (FTC) and trust harm.
   - Action: Remove the city-relabelled quotes now. Show only real, permissioned reviews with their true city, name and date. Confirm that both quotes come from real customers (TO CONFIRM).
   - Verify: No quote appears with more than one city across the site.

2. **[Critical] Location pages canonicalize to the homepage** (Low, Codebase/CMS)
   - Evidence: All 8 location pages and /locations have rel=canonical https://riggscustom.com/ in server HTML (raw_canonical, crawl-summary.json), asking Google to consolidate them into the home page.
   - Action: Self-canonical every indexable page, after or together with the location-page rewrite.
   - Verify: Each /locations/* raw HTML canonical equals its own URL.

3. **[High] Location pages are city-swap duplicates (doorway pattern)** (High, Codebase/CMS)
   - Evidence: After replacing the city name, main content of all 8 location pages is 100% line-identical (difflib, every pair). Includes generic 'historic neighborhood' and 'building codes' claims; 668-685 words each.
   - Action: Rewrite with real local evidence: completed projects and photos, real reviews, city permit office and process, neighborhoods actually served. Keep only cities where this can be shown; noindex or merge the rest.
   - Verify: City-normalised similarity between any two pages is well below 100% and each has unique project content.

4. **[High] Visible email links to a different address** (Low, Codebase/CMS)
   - Evidence: The first mailto on home, contact and terms displays 'info@riggscustom.com' but its href is mailto:riggscustomrenovations@gmail.com; a second link uses info@. Seen site-wide in link extraction. Schema uses info@.
   - Action: Pick one canonical address (info@ suggested, TO CONFIRM it is monitored), fix the href, and use it on GBP, BBB and social profiles.
   - Verify: grep for riggscustomrenovations@gmail.com in rendered HTML returns nothing.

5. **[High] Review schema is self-serving and its quote is not visible** (Low, Codebase/CMS)
   - Evidence: Home and all 6 service pages carry a Review node (5/5, 'Sarah & Mike T.') about the business itself. The quoted text occurs only in JSON-LD on those pages, not in visible HTML. Not eligible for review stars and breaks the visible-content rule.
   - Action: Remove the Review nodes. Do not add first-party aggregateRating.
   - Verify: No Review or AggregateRating in JSON-LD.

6. **[High] '5.0 Rating' and BBB accreditation badges are unsubstantiated on page** (Low, Codebase/CMS)
   - Evidence: Home hero shows a Google logo with '5.0 RATING' and no count or date, and a BBB 'Accredited Business' badge (screenshots/homepage-desktop.png). Google profile and BBB could not be fetched, so both are TO CONFIRM.
   - Action: Confirm current rating and accreditation. Show rating with count and as-of date and link to the source, or remove.
   - Verify: Claim matches the live profile.

7. **[High] Google Business Profile not verifiable and weakly connected** (Medium, Off-Site Accounts)
   - Evidence: Only a short link maps.app.goo.gl/92hUmzPyTTKjybxw6; no Maps embed, place ID or 'leave a review' link. A LeadConnector review widget iframe (links.riggscustom.com/reputation/widgets/review_widget/...) is on home only; its content was not loaded or checked. Category, rating, count, posts, photos and service area are unknown.
   - Action: Owner: confirm the profile is verified, primary category (candidate: Remodeler; extra categories such as Kitchen remodeler and Bathroom remodeler, TO CONFIRM availability), service areas, hidden address, hours, services, photos; add the profile URL to sameAs.
   - Verify: Profile checked in GBP dashboard; sameAs contains its URL.

8. **[High] No review generation or recency signals** (Medium, Off-Site Accounts)
   - Evidence: /testimonials has 4 undated quotes with no source links; no review-request link anywhere. Rating, count, velocity and response rate unmeasured.
   - Action: Request reviews after each project on a steady cadence, reply to all, add a review link; do not gate or incentivise.
   - Verify: Review link live; new reviews and replies visible on GBP.

9. **[Medium] Experience claims are unclear** (Low, Codebase/CMS)
   - Evidence: '15+ Years Experience' (home) sits beside '8 years of dedicated project management' (home, about); 'started in construction at age 15' may reconcile them. 'Hundreds of Projects' is unquantified. TO CONFIRM. (The '18+ years' in terms is a minimum user age, not an experience claim.)
   - Action: State one explanation, e.g. owner's total trade experience versus years in project management and company founding year (TO CONFIRM).
   - Verify: One consistent statement across home and about.

10. **[Medium] Licence, bond and insurance claims lack verification links** (Low, Off-Site Accounts)
   - Evidence: ROC #359112 and 'Licensed, Bonded & Insured' are consistent site-wide, but status, licence class and legal name are unverified (ROC host unreachable). No class, insurer or lookup link shown. Commercial renovation is advertised; whether the class covers it is TO CONFIRM.
   - Action: Verify on the Arizona ROC contractor search; publish licence class and a lookup link.
   - Verify: ROC lookup shows Active, matching name and class.

11. **[Medium] Warranty and permit handling are thinly documented** (Medium, Codebase/CMS)
   - Evidence: A '2-Year Labor Warranty' is claimed with no terms page. Location FAQ 'Do you handle the permitting process in <city>?' has an empty answer container in the DOM (accordion closed), and no location page has FAQ text crawlable.
   - Action: Publish warranty terms and a permits section per city (TO CONFIRM actual practice); render accordion answers in the HTML.
   - Verify: Answer text present in raw HTML.

12. **[Medium] Citation footprint unconfirmed; BBB listed under Tempe** (Medium, Off-Site Accounts)
   - Evidence: Site and schema say Chandler; BBB profile URL is under /az/tempe/. Could be legal or mailing address (TO CONFIRM). Yelp, Houzz, Angi, Nextdoor, Apple Business Connect and Bing Places are not linked and could not be checked; absence is not established.
   - Action: Check the BBB address and either correct it or document why it differs; claim or audit the other listings with identical name, phone, email and URL.
   - Verify: Listing sheet shows matching NAP for each directory.

13. **[Medium] LocalBusiness schema is generic and inconsistent** (Low, Codebase/CMS)
   - Evidence: Type HomeAndConstructionBusiness; name is '...LLC' on home/services and without LLC on location pages under the same @id; location nodes lack areaServed and email; sameAs lists only BBB; no priceRange.
   - Action: Use GeneralContractor, one consistent node (name matching GBP), areaServed on all, sameAs for BBB, Facebook, Instagram, GBP; add license via identifier (ROC 359112, TO CONFIRM).
   - Verify: Schema validator shows one consistent entity.

14. **[Medium] Portfolio gallery lacks project context** (High, Codebase/CMS)
   - Evidence: /gallery: 224 words, 19 'View Project' tiles labelled only by category. Home featured projects name cities (Gilbert, Chandler, Scottsdale, Mesa) without detail.
   - Action: Add project pages with city, scope, before/after and real client quote; link from matching location and service pages.
   - Verify: Location pages link to at least one local project.

15. **[Medium] /services and /locations reuse homepage title** (Low, Codebase/CMS)
   - Evidence: Both (and privacy, terms) use 'Home Remodeling Contractor Chandler AZ | Riggs Custom'.
   - Action: Write unique titles.
   - Verify: Titles unique in crawl.

16. **[Info] No streetAddress or geo in schema** (Low, Codebase/CMS)
   - Evidence: Address is locality and region only. This suits a service-area business that hides its address, though Google's LocalBusiness rich result expects a full address.
   - Action: Do not publish a home address just for schema; keep areaServed. Add streetAddress/geo only if it is a public, staffed location matching GBP.
   - Verify: Matches GBP address visibility.

## Limitations
- Unverified: www.bbb.org, maps.app.goo.gl, azroc.my.site.com, www.yelp.com failed DNS in this session; they must be allowed in network settings to check them. No DataForSEO, Google API or backlink data supplied.
- Proximity is a major local ranking factor outside the site's control; no geo-grid was run.
