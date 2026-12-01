# Visual / Mobile (score 82/100)

## What works
- Desktop 1366x900 and mobile 390x844 render the H1 ('Trusted in-home senior care in Sun City, AZ'), primary CTA 'Request a Free Consultation', 'Call QOLS' and the phone number above the fold.
- No horizontal overflow on homepage, service (/services/personal-care) or location (/locations/surprise) at 390px (scrollWidth 390 = viewport; no overflowing elements).
- Sticky 'Call Now · (623) 806-0751' bar (53px tall, 358px wide) on mobile keeps click-to-call reachable after scrolling; mobile has a 'Menu' button.
- Measured CLS 0.0007 (desktop) and 0 (mobile, 3 pages) in a headless load; all content images carry width/height attributes.
- Primary CTAs are large (56-58px tall); body text mostly 14-18px; h1 40-42px on mobile.
- Skip-to-content link present; viewport meta is width=device-width, initial-scale=1.

## Findings

### [Medium] Header/footer links and top phone link fall below WCAG 2.2 AA 24px target height on mobile
Measured on /, /services/personal-care/, /locations/surprise/ at 390px: 24-29 link targets have height 18-22px (width >=24px): top bar phone link 100x19.8px, footer links such as Our Story 61x18.6, Meet the Team 95x18.6, Companionship Care 134x18.6, inline 'Explore Sun City home care' 204x21, inline tel links 105x18 and 129x22. 45-67 interactive elements per page are under the 48px guideline. (SC 2.5.8 exempts inline-in-sentence links, but footer lists, nav and the header phone link are not exempt unless spacing offsets apply.) Desktop nav links Home/How It Works/Resources/FAQ/Join Our Team are 19.8-23.2px tall and the desktop header phone link is 105x20.8.
- Recommendation: Add padding (e.g. min-height:44px; display:inline-flex; align-items:center) to footer link lists, header phone link and desktop nav anchors; give the top-bar phone link at least 24px (ideally 44px) height.
- Effort: Low | Surface: Codebase/CMS
- Verify: Playwright: all a/button elements in header/footer report boundingClientRect height >=24 (target >=44) at 390px and 1366px.

### [Medium] Five 20x20px form controls (checkboxes) on homepage below 24px
5 INPUT elements measure 20x20px on / (mobile and desktop), likely the care-inquiry checkbox group. If the label is not clickable and adjacent targets do not leave a 24px circle spacing, SC 2.5.8 fails.
- Recommendation: Increase checkbox size to >=24px (or 28px) and ensure the whole label row is the click target.
- Effort: Low | Surface: Codebase/CMS
- Verify: Inspect checkboxes: computed width/height >=24px and label wraps input.

### [Low] Mobile sticky call bar overlaps hero copy in the first viewport
On 390x844 the fixed .sticky-call bar (top 775px, 53px tall) covers the hero sub-line 'Non-medical care where you live. Complete a care inquiry...' (screenshots/homepage-mobile.png). It also reduces visible content on every page by ~70px at the bottom.
- Recommendation: Add bottom padding to the hero/page equal to the bar height plus margin, or hide the bar while the hero CTAs are visible (IntersectionObserver). Ensure body has padding-bottom so the footer is not obscured.
- Effort: Low | Surface: Codebase/CMS
- Verify: Screenshot at 390x844: hero text and CTAs not overlapped; footer last row reachable when scrolled to bottom.

### [Low] Small text sizes on mobile (12-13px)
Mobile homepage: 13 text nodes at 12px and 22 at 13px (service page 5 at 12px, 22 at 13px); most are footer/nav/badge text. Body text is 14-18px (54 nodes at 16px on home). Below the 16px guideline for older readers, which matches the senior-care audience (adult children and seniors).
- Recommendation: Raise footer/meta text to >=14px and body copy to 16-18px; avoid sub-14px text for links.
- Effort: Low | Surface: Codebase/CMS
- Verify: Computed font-size >=14px for all text nodes at 390px.

### [Info] Webfonts from Google Fonts add third-party render dependency; potential text swap shift
home.raw.html loads DM Sans and Playfair Display from fonts.googleapis.com with display=swap and preconnect. Measured CLS was ~0 so no observable shift, but the H1 uses Playfair at 40-61px and the swap could move it on slow connections.
- Recommendation: Optionally self-host the two font families with size-adjust fallbacks, or preload the H1 font file. Low priority.
- Effort: Medium | Surface: Codebase/CMS
- Verify: WebPageTest/Lighthouse CLS stays <0.1 on a throttled mobile profile.

### [Info] Interstitial header/menu pattern: mobile nav is collapsed behind a 'Menu' button
Hamburger 'Menu' button at 390px (screenshots/homepage-mobile.png); nav links in the collapsed panel measured 33px tall in the DOM (below 44-48px guideline but above 24px).
- Recommendation: Consider 44px-high menu rows.
- Effort: Low | Surface: Codebase/CMS
- Verify: Open menu at 390px; each row >=44px tall.

## Notes
- Rendered live via system Node Playwright through the proxy; screenshots in screenshots/homepage-desktop.png (1366x900), homepage-mobile.png (390x844 @2x), service-mobile.png (/services/personal-care), location-mobile.png (/locations/surprise).
- Browser sandbox state was not inspected for the Node run; bundled capture_screenshot.py was not used (no DNS).
- Touch targets measured via getBoundingClientRect on a, button, input, select, textarea and [role=button] elements that were rendered and visible.
- CLS measured in a single headless load without throttling; it is indicative only, not field data. Tablet 768 and laptop viewports were not captured.
- Page-level 'Skip to content' link renders 146x58 at top-left in the DOM; not visible unless focused.
