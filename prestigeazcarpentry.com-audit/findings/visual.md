# Visual / Mobile (score 72/100)

## What works
- No horizontal overflow at 390px or 1366px (scrollWidth == viewport on all 5 pages tested)
- Viewport meta present (width=device-width, initial-scale=1); body font 16px
- Mobile hero: H1 (top 145px), phone bar (top 5px) and 'Free Estimate' CTA (top 547px) all within the 844px first screen
- Clear tap-to-call bar at top of every page; Licensed/Bonded/Insured trust cues in hero
- Low layout shift: CLS 0.0 to 0.0001 on mobile pages, 0.05 homepage desktop, 0.04 /OurProjects desktop (all under 0.1; Playwright, without blocked third-party widgets)

## Findings
### [High] Cookie banner covers ~30% of the mobile first screen and hides the hero CTA
On 390x844 the fixed hl-cookie-consent-banner is 390x255px at top 589px. It overlays the 'Free Estimate' hero button (button top 547px, banner starts 589px, so the button is cut off, see screenshots/homepage-mobile.png). The banner is on every page tested (location-mobile, service-mobile). Desktop: 450x159 bottom-left, not obstructive. First-visit only; banner persists until choice.

Fix: Shrink the mobile banner (single line + two compact buttons, or bottom strip ~100px), or move the CTA above it; keep banner non-blocking. (effort Low; Codebase/CMS)
Verify: Re-capture mobile screenshot at 390x844 with cookies unset; hero CTA fully visible and tappable

### [High] Two different phone numbers; header tel link text and href disagree
Top bar tel link has href 'tel: (520) 445-5824' (with a space) but displays '(520) 675 5151' on every page tested. Other tel links: 'tel:+1 520-675-5151' (desktop hero Call Now) and 'tel:(520) 675 5151' (footer). Tapping the most prominent mobile call link dials (520) 445-5824, not the number shown. Malformed tel: values (spaces, no +1) may also fail on some devices.

Fix: Use one number; set href='tel:+15206755151' (TO CONFIRM which number is correct) on all tel links, matching displayed text and schema. (effort Low; Codebase/CMS)
Verify: grep all a[href^=tel] on rendered pages: all identical E.164 values matching visible text

### [High] Licence number inconsistent: hero shows ROC 262618, everywhere else ROC 362618
Homepage hero badge reads 'ROC 262618' (2 occurrences in home.raw.html) while schema/body text shows 'ROC 362618' (5 occurrences). Only one can be the real AZ ROC licence; trust/compliance and E-E-A-T risk. Verify at roc.az.gov (TO CONFIRM).

Fix: Correct the hero text to the verified licence number. (effort Low; Codebase/CMS)
Verify: Rendered text contains only one ROC number across all pages

### [Medium] Touch targets below WCAG 2.2 AA 24x24 (SC 2.5.8)
Measured by script (visible a/button/input). Mobile homepage: 12 of 57 targets below 24px in a dimension; /TucsonAZ and /CustomHomeFraming: 8 of 41 each. Failures: top-bar phone link 150x21; hamburger 'Toggle menu' 20x37; 'Learn More' links 116x21 (4 on home); 'Read more' buttons 75x17; testimonial pager dots 10x10 (3+). Also 36-47 targets under the 48px recommended size on each page. Desktop header email button 261x17.

Fix: Add padding/min-height 44-48px to these controls; enlarge pager dots or add padding; make hamburger at least 44x44. (effort Low; Codebase/CMS)
Verify: Re-run target-size script: 0 targets < 24px

### [Medium] Three H1s on homepage (two visually hidden on mobile)
Desktop: H1s 'Expert Structural Framing based in Tucson AZ' (top 239), 'Get a Free Estimate' (197), 'We respond quickly' (238), all rendered visible/stacked at similar positions; on mobile the latter two are display:none. Splits heading hierarchy.

Fix: Keep one H1; convert the others to H2/H3 or p. (effort Low; Codebase/CMS)
Verify: Exactly 1 H1 per page in rendered DOM

### [Low] Testimonial slider elements extend past viewport (clipped carousel)
On mobile, .testimonial-item right edge = 750px in a 390px viewport. Not causing page scroll (scrollWidth 390) because it is clipped by an overflow container, but off-screen slides are in the layout. Pager dots 10px.

Fix: Acceptable if swipe works; verify carousel is keyboard/touch operable. (effort Low; Codebase/CMS)
Verify: Manual swipe test on mobile device

### [Low] Fixed full-viewport background layer (bg-fixed) on all pages
A position:fixed 'bgCover bg-fixed' div covers the viewport (1366x900 / 390x844). Fixed backgrounds can cause scroll jank on mobile Safari/low-end devices. No sticky header observed other than the fixed layer and cookie banner.

Fix: Use scroll attachment on mobile if jank is reported. (effort Low; Codebase/CMS)
Verify: Test scroll performance on a mid-range phone

### [Info] Large above-the-fold H1 and heavy hero: homepage DOM 12,664px tall on mobile, 758KB HTML
Mobile homepage is 12,664px tall (about 15 screens); location/service pages 4,750-5,830px. Hero font 73px desktop, 45px mobile; body 16px min with 14px used for small labels (6-8 elements/page), acceptable.

Fix: Consider trimming homepage length / repeated gallery blocks. (effort Medium; Codebase/CMS)
Verify: n/a

## Notes
- Captured with system Node Playwright via proxy; screenshots in /home/user/Claude-SEO-Agent/prestigeazcarpentry.com-audit/screenshots/ (homepage-desktop 1366x900, homepage-mobile 390x844@2x, location-mobile, service-mobile).
- Limitation: leadconnectorhq widgets/backend, GTM, Cloudflare insights and challenges.cloudflare.com were blocked by network policy, so chat widget, forms and any widget-driven popups/CLS did not render. Missing widgets are not treated as defects; the cookie banner did render.
- Chromium sandbox status of Node Playwright launch not reported by script; bundled capture_screenshot.py not used (DNS).
- Popups/overlays: only the cookie consent banner detected; no modal/interstitial.
