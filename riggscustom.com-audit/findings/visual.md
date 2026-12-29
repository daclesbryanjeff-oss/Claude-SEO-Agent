# Visual & Mobile UX
Score: None

## Screenshots
screenshots/: homepage-desktop.png (1440x900), homepage-mobile.png, service-mobile.png, location-mobile.png (390x844), home-laptop.png, home-tablet.png, and *-consent-banner.png.

## Above the fold
Passes on desktop and mobile: H1, value statement and estimate CTA are visible once the consent banner is dismissed. On desktop the trust row (licence, ROC, BBB, rating) is also visible.

## What works
- H1 and 'Get A Free Estimate' CTA are above the fold on homepage desktop (1440x900) and mobile (390x844), and on kitchen and Mesa mobile (screenshots/*.png).
- Sticky header on all viewports; desktop header carries a 'Get A Free Estimate' button and top-bar phone link; mobile has a fixed 56x56 tap-to-call button.
- Body text is 16-20px; no sub-16px text measured on the four captured pages.
- Mobile menu exposes all sections plus an estimate button; primary CTAs are 48-58px tall.
- Lab CLS near zero (0.003 desktop, 0 mobile); no horizontal overflow on homepage at 390/768/1366/1440.

## Findings
### [High] Visible email 'info@riggscustom.com' links to a Gmail address
Header top bar displays info@riggscustom.com but its href is mailto:riggscustomrenovations@gmail.com (raw/pages/home.html; desktop DOM). Elsewhere info@ links to info@. Visitors write to an address other than the one shown.
- Fix: Confirm the monitored inbox (TO CONFIRM) and make text and href match, preferably the domain address. (effort Low)
- Verify: Every mailto href equals its visible text.
### [Medium] Horizontal overflow on service and location pages at 390px
On /services/kitchen-remodeling and /locations/mesa the mobile layout viewport widens to 409px (scrollWidth 409). The 'Request Your Remodeling Quote' button is 393px wide (right edge 403px; nowrap); rotated '-inset-4' decorative blocks reach 409px. Only these two pages were measured; templates suggest the rest are affected.
- Fix: Let the button wrap (white-space: normal; max-width:100%) and add overflow-x: clip to the decorated sections. (effort Low)
- Verify: At 390px with mobile emulation, document.documentElement.scrollWidth == 390.
### [Medium] Cookie banner covers the mobile hero CTAs on first visit
The consent card is 358x372px (about 44% of a 844px screen) and hides both hero buttons (screenshots/homepage-mobile-consent-banner.png). On service/location pages it spans y=498-870.
- Fix: Use a compact bottom bar on mobile (short text, buttons in a row). (effort Low)
- Verify: At 390x844 the hero estimate button is fully visible with the banner open.
### [Medium] Icon-only call button and hamburger have no accessible name
The floating tel: link (md:hidden fixed) and the header menu <button> contain only an icon, with no aria-label or text in the DOM. Hamburger hit box is 32x32px.
- Fix: Add aria-label='Call (480) 463-6651' and 'Open menu' with aria-expanded; pad the hamburger to 48x48. (effort Low)
- Verify: Accessibility tree shows names for both controls.
### [Low] Mobile shows no phone number or sticky estimate CTA
The top bar with the number is hidden on mobile; only an unlabeled round phone icon persists. No estimate button stays on screen while scrolling pages that are 11,000-18,000px tall.
- Fix: Add a two-button sticky bottom bar: 'Call' and 'Free Estimate'. (effort Low)
- Verify: Both actions visible at any scroll depth at 390px.
### [Low] Oversized mobile header
Header is 119px (112px logo), about 14% of a 844px viewport, and stays fixed while scrolling.
- Fix: Reduce logo to about 56-64px on mobile. (effort Low)
- Verify: Header height <= 80px at 390px.
### [Info] Footer text links are 20px tall
Service and area links are 20px high. They likely pass WCAG 2.2 2.5.8 via the spacing exception (38px vertical pitch) but are below the 48px usability guideline.
- Fix: Add vertical padding to reach 44-48px. (effort Low)
- Verify: Footer link box height >= 44px.

## Notes
- widgets.leadconnectorhq.com and links.riggscustom.com (review widget) were blocked by the sandbox, as was googletagmanager; chat popup, lead forms and review widget could not be assessed visually. Not site defects.
- Cookie banner was dismissed with 'Accept All' for the clean screenshots; *-consent-banner.png shows the first-visit state.
- The hero shows '15+ Years Experience' and a '5.0 RATING' Google badge; both claims TO CONFIRM.
- Lab LCP element on all four pages is a CSS background image (600-820ms on datacenter network, not field data). See images.md.
- Playwright ran system Chromium through the session proxy; bundled capture_screenshot.py is unusable here (no local DNS).
