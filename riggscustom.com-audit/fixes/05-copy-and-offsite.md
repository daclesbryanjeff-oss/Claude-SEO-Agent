# Copy fixes, location-page plan, trust block, off-site tasks

Rule: publish nothing marked TO CONFIRM until the owner verifies it. `[BRACKETS]` are blanks to fill with real data.

## 1. Do first
| # | Where | Current | Replace with |
|---|---|---|---|
| 1 | All 8 location pages, "What Your Neighbors Are Saying" | Sarah & Mike T. / David R. quotes | Delete the section. Restore only with a sourced review from that city. |
| 2 | Header email link (site-wide) | href `mailto:riggscustomrenovations@gmail.com` | `mailto:info@riggscustom.com` (TO CONFIRM mailbox is monitored) |
| 3 | All project photos | EXIF GPS present | Strip metadata, re-upload, delete originals from the media library |
| 4 | Home/service JSON-LD | `Review` node | Delete |
| 5 | /testimonials and home | All quotes | TO CONFIRM each is a real customer with permission; delete any that is not |

## 2. Exact copy changes
| Page | Current | Replacement |
|---|---|---|
| Home badge | 15+ Years Experience | In Construction Since Age 15 (TO CONFIRM) |
| Home badge | Hundreds of Projects | [NUMBER] Projects Completed (TO CONFIRM; remove if no record) |
| Home badge | 5.0 Rating | [RATING] on Google, [N] reviews, linked (TO CONFIRM; else remove) |
| /testimonials | Join the hundreds of satisfied homeowners who have transformed their properties with Riggs Custom Renovations. | See what a remodel with Riggs Custom Renovations involves, then request a free estimate. |
| Bathroom page | We use industry-leading waterproofing systems to ensure your new shower is completely leak-proof, protecting your home from water damage. | We install a waterproofing system (such as Schluter-Kerdi, TO CONFIRM) behind shower tile to protect your home from water damage. |
| Bathroom page | built to last a lifetime | built to last, and backed by our 2-Year Labor Warranty (TO CONFIRM) |
| Bathroom FAQ | This creates a continuous, watertight seal that guarantees your shower will never leak or harbor hidden mold. | This creates a continuous waterproof layer behind the tile. Our labor is covered by a 2-Year Warranty; material warranties follow the manufacturer's terms. (TO CONFIRM) |
| Bathroom body | when it comes to waterproofing and plumbing | in waterproofing and plumbing |
| Kitchen page | As the leading kitchen remodel contractor in Gilbert, Chandler, Mesa | As a kitchen remodeling contractor serving Gilbert, Chandler, Mesa |
| Location heroes | Arizona's premier remodeling contractor | a licensed Arizona remodeling contractor (ROC #359112) |
| Gallery/home slider | Before / After on the living space, bathroom and full-home pairs | Use true before photos, or label During / After |

## 3. Titles and descriptions
| URL | Title | Description |
|---|---|---|
| /services | Remodeling Services in the East Valley / Riggs Custom | Kitchen, bathroom, whole-home, flooring, painting and commercial renovation services from a Chandler contractor. ROC #359112. |
| /locations | Areas We Serve: East Valley and Phoenix / Riggs Custom | See the eight Arizona cities we serve, from Gilbert and Chandler to Scottsdale and Phoenix, and request a free estimate. |
| /privacy-policy | Privacy Policy / Riggs Custom Renovations | How Riggs Custom Renovations collects, uses and protects your information, including SMS and email consent. |
| /terms-and-conditions | Terms and Conditions / Riggs Custom Renovations | Terms for using our website and SMS and email messaging programs, including how to opt out. |
| /contact | Contact Riggs Custom Renovations / Free Estimate | Call (480) 463-6651 or send your project details. Mon-Fri, 8 to 5. We reply within 24 hours (TO CONFIRM). |

Write the separator shown as `/` here as the pipe character in the CMS.

## 4. Location-page uniqueness plan
Order: Chandler (home base), Gilbert, Mesa, then others only as project evidence exists. Until a city has evidence, set it to `noindex, follow` and keep it listed on /locations.

Each city page needs:
1. Two or three real projects in that city: neighborhood or ZIP area (no street address, client permission), scope, duration, one problem solved, matched before/after photos with GPS stripped.
2. One sourced review from a customer in that city, with source link. None available means no review block.
3. Local permit facts checked against the city's building department, with a link and check date.
4. Housing notes from real job experience (typical build era, common issues). Do not reuse "historic neighborhood" where it does not apply.
5. City-specific FAQs with answers in the HTML.
6. Remove the generic six-service grid copy; replace with short links.
7. Self-referencing canonical (see technical findings).

Interview questions for Tanner, per city: Which jobs have you done there? What did the house need? What surprised you? Which permits or HOA rules applied? How long did it take? Can we name the area and use photos?

Template:
> **Kitchen remodel near [AREA], [CITY]** ([MONTH YEAR], [N] weeks). The home, built around [ERA], had [PROBLEM]. We [WORK DONE]. [CLIENT QUOTE, sourced].

## 5. Trust block (home, about, service and city pages; server-rendered text)
> **Riggs Custom Renovations LLC**, founded by Tanner Riggs in [YEAR] (TO CONFIRM), based in Chandler, AZ.
> - Arizona ROC #359112, class [CLASS] (TO CONFIRM), [link to the AZ ROC licence lookup]
> - Bonded and insured: general liability [CARRIER / LIMIT], workers' compensation [STATUS] (TO CONFIRM)
> - 2-Year Labor Warranty: [what is covered, exclusions, how to claim] (TO CONFIRM)
> - Tanner: in construction since age 15; ASU Business Entrepreneurship degree; 8 years in project management (TO CONFIRM)
> - Work performed by [in-house crew / licensed subcontractors] (TO CONFIRM)
> - (480) 463-6651, info@riggscustom.com, Mon-Fri 8:00-5:00

Commercial and HVAC/electrical/plumbing claims: TO CONFIRM they fall within the licence class or are done by licensed subcontractors, and say so.

## 6. New content, in priority order
1. Warranty page. 2. Process page (estimate to walkthrough). 3. One case study each for kitchen and bathroom. 4. Cost-driver guide for kitchen and bathroom (ranges only from your own jobs, TO CONFIRM). 5. Visible FAQ answers on all pages.

## 7. Off-site tasks
1. Google Business Profile: confirm it is verified and set as service-area; match name, phone, hours, website; add project photos (GPS stripped); list services and cities.
2. Ask every completed client for a Google review with a direct link. No incentives or filtering by sentiment.
3. BBB: listing is under Tempe, site says Chandler. TO CONFIRM and align.
4. Claim or align Yelp, Nextdoor, Houzz, Angi, Bing Places, Apple Business Connect with identical name, phone, email and website (existence TO CONFIRM).
5. Check the AZ ROC record shows the same legal name and city.
6. Facebook and Instagram: show info@ and the site URL; post project write-ups that link to the case studies.
7. Add Facebook, Instagram and the Google profile to `sameAs` (only BBB is there now).
8. Earn local mentions: East Valley chambers, supplier or manufacturer installer directories (only where actually a member or certified).
