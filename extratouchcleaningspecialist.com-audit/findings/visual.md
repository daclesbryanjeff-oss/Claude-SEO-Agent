# Visual / Mobile findings

Screenshots: ../screenshots/homepage-desktop.png, homepage-mobile.png, service-mobile.png, reviews-mobile.png

## What works
- Desktop (1366x900) above the fold shows logo, tap-to-call (801) 674-9509, yellow 'Book Online' button, nav, H1 'Discover the Extra Touch Difference', subhead 'Professional Carpet Cleaning for a Healthier, More Vibrant Home' and a second 'Book Online' CTA, all without scrolling (screenshots/homepage-desktop.png).
- Mobile (390x844) shows a full-width blue bar with a large tap-to-call number (tel:8016749509) at the very top of every page tested, plus a hamburger menu (40x40 CSS px) and, on the homepage, the 'Book Online' hero button within the first viewport (screenshots/homepage-mobile.png).
- No horizontal scroll: scrollWidth = 390 = viewport on /, /carpet-cleaning, /reviews. Base font 16px, H1 30px on mobile.
- No cookie banner appeared on any tested page.
- White text on darkened carpet hero is high contrast; the yellow CTA with black text is clearly legible.

## Findings
### [Info] Reviews page shows a blank white area below the hero in this render
screenshots/reviews-mobile.png: below the H1 'Read Our Customer Reviews' the first viewport is empty white. The reviews are most likely a third-party widget; render-blocked hosts (api.housecallpro.com, static-cdn.dwhitelabel.com, rtc.multiscreensite.com) are not reachable from this sandbox, so this may be a test limitation, not a site defect. Note that reviews page has only 175 rendered words.

Fix: Verify in a real browser that the reviews widget renders. Also consider static, crawlable review text (with attribution to the source platform) so the page has indexable content if the widget fails. (effort Low; Codebase/CMS)

### [Low] Mobile 'Book Online' and some secondary text links are under the 24px height measured on the element
Measured interactive element boxes at 390px: Book Online link spans 22px high inside a visually ~44px yellow pill on the homepage hero (the pill itself meets 24px; inner link box is 22px). In the mobile menu/footer, links 'View all Reviews' (120x22), 'Chat with us' (280x22), 'call icon' (272x22) and the logo link (189x22) are 22px tall; footer 'housecallpro.com' link is 135x16 (13px on /carpet-cleaning). Counts below 24px height: 17 elements on /carpet-cleaning. WCAG 2.2 SC 2.5.8 (24x24 min) has spacing/inline exceptions, so most are likely compliant but the 16px/13px housecallpro link and stacked 22px links are at risk.

Fix: Add padding to footer/utility links so the tap area is at least 24px (ideally 44-48px) high; verify the hero Book Online hit area covers the whole yellow pill. (effort Low; Codebase/CMS)

### [Low] Top bar phone number is the only tap-to-call above the fold on mobile; no sticky call/book bar
The (801) 674-9509 bar at the top is a real tel: link (140x27 CSS px, large type), good. On inner pages (/carpet-cleaning, /reviews) there is NO Book Online button in the first mobile viewport (only the call bar and hamburger); the first viewport is logo plus hero H1. On /carpet-cleaning the 7 Book Online buttons appear only further down. The logo block (~136px logo plus 160px of header) consumes about 345px of the 844px viewport before hero content.

Fix: Add a Book Online button in the mobile header or a sticky bottom call/book bar on inner pages; reduce mobile header height. (effort Low; Codebase/CMS)

### [Low] Above-the-fold copy does not state the service area or business type in the H1
Hero H1 is 'Discover the Extra Touch Difference' (brand slogan, black text in DOM but white-rendered). Sandy, UT only appears in the band below the hero (desktop: at y~880, just under the fold; mobile: at y~1250/2=625 CSS px, inside the first viewport). The service-page hero uses 'Comprehensive Carpet Cleaning Services' without a location. The /carpet-cleaning page has a second H1 ('Experience the Extra Touch') at y=4663.

Fix: Put 'Carpet Cleaning in Sandy, UT' in the H1 or first hero line; make the second H1 an H2. (effort Low; Codebase/CMS)

### [Info] Mobile navigation is collapsed behind a hamburger; no visible service links
Hamburger is 40x40 CSS px (meets 24px minimum, below the 44-48px guideline). Expanded menu items are 48-76px high, which is good.

Fix: Enlarge hamburger to >=44px. (effort Low; Codebase/CMS)

## Notes
- Screenshots: screenshots/homepage-desktop.png (1366x900), homepage-mobile.png, service-mobile.png (/carpet-cleaning), reviews-mobile.png (all 390x844 @2x, iPhone UA). Playwright via proxy; browser sandbox status was the default of the system Node Playwright.
- Blocked hosts (booking/chat widget api.housecallpro.com, GTM, rtc.multiscreensite.com) did not load; the floating 'Chat with us / call icon / book online icon' widget items were present in the DOM, but their on-screen behavior is untested.
- Text contrast measured visually only (white on darkened image, yellow button black text); no pixel contrast ratio computed. Hero H1 computed color is black in the DOM but renders white via an overlay/animation state: TO VERIFY with a contrast tool.
- Score left null per instructions.
