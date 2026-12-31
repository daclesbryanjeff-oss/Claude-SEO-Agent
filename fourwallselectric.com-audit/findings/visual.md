# Visual / Mobile (score: 74)

Screenshots in ../screenshots/: homepage-desktop (1440x900), homepage-mobile (390x844), service-panel-upgrades-mobile, city-glendale-mobile, homepage-laptop, homepage-tablet, homepage-375, our-work-mobile, contact-mobile, *-nocookie, homepage-mobile-menu.

## What works
- H1 is above the fold on every viewport tested (1440x900, 1366x768, 768x1024, 390x844, 375x812).
- Schedule and Call buttons are above the fold on home (mobile y=409-517), service and city pages; a sticky CALL/SCHEDULE bar (48 px high) stays visible on mobile.
- No horizontal page scroll on any tested page (scrollWidth equals viewport width); elements past the edge are clipped carousel slides.
- Viewport renders correctly, body font 16px; mobile menu opens with large rows and CALL NOW / SCHEDULE ONLINE buttons.
- No link or button without a computed accessible name in the tested DOMs; hamburger is labelled 'Toggle menu'.
- Desktop header shows phone and Schedule Now; licence ROC #359404 and 2-year warranty appear in the home hero.

## Findings

### [Medium] Cookie banner covers hero CTAs and the sticky call bar on first visit
At 390x844 the banner is 310 px tall (y=518-828). It hides both hero buttons on the service page (y=536 and 604) and the Glendale page (y=506 and 574) and the whole sticky CALL/SCHEDULE bar on all tested pages. At 1366x768 and 1440x900 it covers the home hero Schedule button and trust chips (screenshots/homepage-desktop.png, service-panel-upgrades-mobile.png).
- Fix (Low, Codebase/CMS): Use a compact bottom bar (about 120 px or less) placed above the sticky call bar, or delay it; keep accept and reject equally reachable.
- Verify: First-visit screenshot at 390x844 shows hero CTAs and the call bar unobstructed.

### [Medium] Review carousel dots fail WCAG 2.2 AA target size
35 buttons labelled 'Review set N' are about 2.6 x 8 px (active 10 x 8) spaced about 10 px apart, so neither the 24x24 minimum nor the spacing exception is met. Seen on home, service and Glendale pages.
- Fix (Low, Codebase/CMS): Show previous/next arrows and a few 24x24 hit areas instead of 35 dots.
- Verify: Each carousel control is at least 24x24 CSS px or has a 24 px spacing circle with no overlap.

### [Low] Many tap targets are below the 48 px mobile guideline
Home mobile: 89 of 120 visible targets are under 48 px in one dimension. 'Learn More' links are 94x20 and service-area links about 19 px tall (they pass WCAG 2.5.8 by spacing). Cookie close is 24x24.
- Fix (Low, Codebase/CMS): Pad text links to at least 44-48 px tall.
- Verify: Re-measure at 390 px.

### [Low] Small text used widely
About a third of leaf text elements on home, service and city mobile pages are under 14 px (49 of 139 on home).
- Fix (Low, Codebase/CMS): Raise labels and secondary copy to 14 px or more.
- Verify: Computed font sizes.

### [Low] Hero text over busy photos has weak contrast
Visual observation: the Glendale city subheading (light grey over a bright aerial) and the service subheading over the breaker photo are harder to read. Contrast ratio not measured.
- Fix (Low, Codebase/CMS): Darken the hero overlay and use white text.
- Verify: Text contrast at least 4.5:1 against the composited background.

### [Low] Hamburger has no aria-expanded state
The 'Toggle menu' button exposes no aria-expanded before or after opening.
- Fix (Low, Codebase/CMS): Add aria-expanded and aria-controls.
- Verify: Attribute toggles true/false.

### [Info] Repeated 'Learn More' link text
Service cards use identical 'Learn More' labels.
- Fix (Low, Codebase/CMS): Use 'Learn more about panel upgrades' or aria-label.
- Verify: Link names are unique.

## Notes and limits
- Playwright is served the client-rendered app, the same as real browsers.
- Blocked in sandbox: GTM, link.leadmastermedia.com lead form iframe, Google Maps embed. Blank form/map areas are not site defects and the form's fields, labels and target sizes were NOT checked. No chat widget was observed; third-party blocking limits that conclusion.
- Rendered with Playwright default Chromium launch (headless default runs without the Chromium sandbox).
- Full-page captures were measured but not kept.
