# Images to fix: riggscustom.com (checked 2026-12-30)

## 1. Photos that still show where they were taken (17), fix first

These photos still contain GPS location data. The site now serves them resized, but the image service keeps the location, and the original files are still public.

**Fix for each one:**
1. Find the photo in the GoHighLevel media library by the start of its file name (the ID column).
2. Re-export it without location data (on iPhone: Share → Options → turn off Location).
3. Upload it, swap it into the page, and **delete the original**.

| # | File ID (start of name) | Original size | Shows (alt text) | Used on |
|---|---|---|---|---|
| 1 | `e6bf4a0c` | 3.8MB (4032x3024) | full home renovation gilbert az - Luxury | /services/full-home-renovation |
| 2 | `5ed0ad4f` | 3.5MB (4032x3024) | Full Home Before | / |
| 3 | `bc556f42` | 3.5MB (4032x3024) | Bathrooms Remodel | /gallery |
| 4 | `7831e9d1` | 3.4MB (4032x3024) | Bathroom Remodeling | /, /about, /services +3 more |
| 5 | `1a632c5e` | 3.3MB (4032x3024) | Bathrooms Remodel | /gallery |
| 6 | `a27f5274` | 3.3MB (4032x3024) | Interior Painting | /, /about, /locations/apache-junction +13 more |
| 7 | `5feb52a2` | 3.2MB (4032x3024) | Beautiful home remodel in Apache Juncti | /, /gallery, /locations/apache-junction +9 more |
| 8 | `03dd9e19` | 3.1MB (4032x3024) | Bathrooms Remodel | /gallery, /services/bathroom-remodeling, /testimonials |
| 9 | `c3dae622` | 3.0MB (4032x3024) | whole home remodel scottsdale az - Spaci | /services/full-home-renovation |
| 10 | `c4e8e4b7` | 2.9MB (4032x3024) | Bathrooms Remodel | /gallery |
| 11 | `487f7737` | 2.9MB (4032x3024) | Bathrooms Remodel | /gallery |
| 12 | `76477d20` | 2.6MB (4032x3024) | Full Home Remodeling | /, /about, /locations/apache-junction +14 more |
| 13 | `8cfe452c` | 2.0MB (1920x2560) | Bathroom Remodeling | /, /gallery, /locations/apache-junction +10 more |
| 14 | `cbbb6511` | 2.0MB (1920x2560) | Bathrooms Remodel | /gallery, /privacy-policy |
| 15 | `9a235fc6` | 0.9MB (1536x2048) | Bathrooms Remodel | /contact, /gallery |
| 16 | `f24a11a2` | 0.8MB (1536x2048) | Bathroom After | / |
| 17 | `cc4f15d9` | 0.2MB (900x1200) | Bathroom Before | / |

The file IDs are the start of the file names under `vibe.filesafe.space/1780881396095245587/attachments/`.

## 2. Files still served at full size (2)

| File | Size | Fix |
|---|---|---|
| Favicon `d4e502c9` (PNG, 4167x4167) | 1.0 MB | Replace with a 512x512 PNG (under 30 KB), or add `favicon.ico` plus 32px and 180px icons |
| Chat widget avatar `6a2bd7be` (PNG on assets.cdn.filesafe.space) | 2.0 MB | Upload a 200x200 avatar in the chat widget settings (under 30 KB) |

## 3. Alt text to tidy (optional)

- Several images have empty alt text, including hero and background photos (`05437614`, `7c25483d`, `0d2144ce`, `03ab680a`, `862ca0ff`, `9ec3021d`, `db854542`, `c124ec5c`). Leave alt empty if an image is decorative; otherwise describe it, e.g. "Modern kitchen remodel in Chandler, AZ".
- Gallery photos all say "Bathrooms Remodel". Describe each one, e.g. "Walk-in shower with gray tile, Gilbert AZ".

## Already fine

All other photos are served resized (WebP, 480/828/1600px) with lazy loading and width/height set. The logo and the Facebook, Instagram and Google icons are also served resized.
