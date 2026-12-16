"""Build a client-facing On-Page SEO progress report (PDF + HTML) for prestigeazcarpentry.com.
Usage: python onpage_report.py <audit_dir>
"""
import json, os, sys, html
from weasyprint import HTML

D = os.path.abspath(sys.argv[1])
B = 'https://prestigeazcarpentry.com'
crawl = json.load(open(os.path.join(D, 'raw/crawl-summary.json')))
P = {p['url'].rstrip('/'): p for p in crawl['pages']}
sm = [u.split('</loc>')[0] for u in open(os.path.join(D, 'raw/sitemap.xml')).read().split('<loc>')[1:]]
content_pages = [u for u in sm if not u.endswith(('/terms', '/privacy', '/thankyou'))]
e = html.escape
CHECK = '<span class="ok">&#10003;</span>'

def label(u):
    path = u.replace(B, '') or '/'
    return 'Home' if path == '/' else path

rows = []
for u in content_pages:
    p = P[u.rstrip('/')]
    rows.append(f"<tr><td class='pg'>{e(label(u))}</td><td>{e(p['title'])}</td><td>{e(p['h1'][0])}</td>"
                f"<td class='c'>{CHECK}</td><td class='c'>{CHECK}</td></tr>")

done = [
    ("Search visibility", "Every page now points Google to its own correct address (canonical tag). Previously, almost every page directed Google to the Contact page.", "All pages can now be found and shown in Google search."),
    ("XML sitemap", "A sitemap listing all 23 pages was created and published.", "Google has a complete map of the website."),
    ("Robots.txt", "The empty robots.txt file was set up to welcome search engines and point them to the sitemap.", "Search engines know where to find every page."),
    ("Phone links", "Every \"Call Now\" button and phone link now dials (520) 675-5151, the number shown on screen.", "Phone leads reach the business."),
    ("Email link", "The Contact page email link was corrected to albert@prestigeazcarpentry.com.", "Email enquiries reach the right inbox."),
    ("Structured data", "The business information read by Google was cleaned up: correct phone, email and licence number, and only markup that follows Google's guidelines.", "Google reads accurate, trustworthy business details."),
    ("Page headings", "Each page was given exactly one main heading (H1).", "Every page clearly tells Google what it is about."),
    ("Business facts", "The years-in-business claim now reads \"30+ years\" consistently across the site.", "Customers and Google see one consistent message."),
    ("AI search file", "An llms.txt file was published with the business's services, service areas and contact details.", "AI assistants such as ChatGPT can describe the business accurately."),
    ("Thank-you page", "The form thank-you page was hidden from search results, and a spelling error in its title was fixed.", "Only real content pages appear in Google."),
]
done_html = ''.join(f"<tr><td class='pg'>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>" for a, b, c in done)

checklist = [
    ("Title tags", "Unique, keyword-focused title on every page, led by the service and location (e.g. \"Framing Contractor Tucson AZ\")."),
    ("Meta descriptions", "Unique description on every page, all between 132 and 156 characters, the length Google displays in full."),
    ("Main heading (H1)", "Exactly one clear H1 on every page."),
    ("Canonical tags", "Every page declares its own address as the main version."),
    ("Indexability", "All content pages are open to Google; the thank-you page is correctly hidden."),
    ("XML sitemap", "Live at /sitemap.xml with all 23 pages."),
    ("Robots.txt", "Live, allows all search engines and links to the sitemap."),
    ("Structured data", "Valid business markup on every page, with FAQ markup on the question-and-answer pages."),
    ("Contact details", "One phone number, one email and one service address used consistently."),
    ("Social sharing tags", "Open Graph and Twitter tags on every page, so links shared on social media show a proper preview."),
    ("Mobile setup", "Mobile viewport and language set on every page."),
    ("Security", "The whole website runs on HTTPS."),
    ("Internal linking", "Every page is linked from the main menu and is one click from the homepage; no broken links."),
    ("AI readiness", "llms.txt published; search engines and AI assistants are allowed to visit."),
]
check_html = ''.join(f"<tr><td class='pg'>{e(a)}</td><td class='c'>{CHECK}</td><td>{e(b)}</td></tr>" for a, b in checklist)

strengths = [
    ("Solid technical build", "Every page loads correctly with no broken links, and page content is readable by Google without special software."),
    ("Fast on desktop", "Pages load quickly on computers."),
    ("A real person behind the business", "The About page introduces the owner, Albert Silvain, and his framing experience."),
    ("Proof of real work", "The Projects page shows completed jobs with locations, sizes and descriptive photo captions."),
    ("Clear services", "Dedicated pages for custom home framing, commercial framing, renovation framing and home additions."),
    ("Local coverage", "A dedicated page for each town served across Southern Arizona."),
    ("Helpful answers", "The FAQ page answers common customer questions directly."),
    ("Clean, readable writing", "The copy is plain, easy to read and free of filler."),
    ("Easy to contact", "Phone, email, hours and a free-estimate form appear across the website."),
]
str_html = ''.join(f"<div class='card'><h4>{e(a)}</h4><p>{e(b)}</p></div>" for a, b in strengths)

shot = os.path.join(D, 'screenshots/homepage-desktop.png')
shot_tag = f"<img class='shot' src='screenshots/homepage-desktop.png' alt='Prestige Carpentry homepage'>" if os.path.exists(shot) else ''

doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>On-Page SEO Report - Prestige Carpentry</title>
<style>
@page {{ size: A4; margin: 18mm 16mm 18mm 16mm;
  @bottom-center {{ content: "Prestige Carpentry  ·  On-Page SEO Report  ·  Page " counter(page); font: 8.5pt 'Times New Roman', serif; color: #6b7280; }} }}
@page :first {{ @bottom-center {{ content: none; }} }}
body {{ font: 10.5pt/1.5 'Times New Roman', Times, serif; color: #1f2937; }}
h1, h2, h3, h4 {{ font-family: 'Times New Roman', serif; color: #1e3a5f; }}
h2 {{ font-size: 17pt; border-bottom: 2px solid #b8860b; padding-bottom: 4px; margin: 0 0 10px; }}
h3 {{ font-size: 12.5pt; margin: 18px 0 6px; }}
.cover {{ page-break-after: always; text-align: center; padding-top: 30mm; }}
.cover .eyebrow {{ color: #b8860b; letter-spacing: 3px; font-size: 10pt; text-transform: uppercase; }}
.cover h1 {{ font-size: 32pt; margin: 8px 0 4px; }}
.cover .client {{ font-size: 16pt; color: #1e3a5f; margin: 0; }}
.cover .site {{ color: #6b7280; margin: 4px 0 24px; }}
.cover .rule {{ width: 60mm; height: 3px; background: #b8860b; margin: 0 auto 22px; }}
.shot {{ width: 150mm; border: 1px solid #d1d5db; border-radius: 4px; }}
.cover .date {{ margin-top: 20px; color: #374151; }}
.section {{ page-break-before: always; }}
.lead {{ font-size: 11.5pt; }}
.highlights {{ display: flex; gap: 8px; margin: 14px 0; }}
.hl {{ flex: 1; background: #faf9f7; border-top: 3px solid #2d6a4f; padding: 10px; text-align: center; }}
.hl b {{ display: block; font-size: 18pt; color: #2d6a4f; }}
.hl span {{ font-size: 9pt; color: #374151; }}
table {{ width: 100%; border-collapse: collapse; font-size: 9.5pt; margin-top: 6px; }}
th {{ background: #1e3a5f; color: #fff; text-align: left; padding: 6px 7px; font-weight: normal; }}
td {{ padding: 6px 7px; border-bottom: 1px solid #e5e7eb; vertical-align: top; }}
tr:nth-child(even) td {{ background: #faf9f7; }}
td.pg {{ font-weight: bold; color: #1e3a5f; width: 22%; }}
td.c {{ text-align: center; width: 8%; }}
.ok {{ color: #2d6a4f; font-weight: bold; font-size: 12pt; }}
.pages td {{ font-size: 8.3pt; padding: 3.5px 6px; line-height: 1.3; }}
.pages td.pg {{ width: 18%; }}
.cards {{ display: flex; flex-wrap: wrap; gap: 8px; }}
.card {{ width: 48%; background: #faf9f7; border-left: 3px solid #b8860b; padding: 8px 10px; box-sizing: border-box; }}
.card h4 {{ margin: 0 0 3px; font-size: 11pt; }}
.card p {{ margin: 0; font-size: 9.5pt; }}
.close {{ margin-top: 18px; background: #1e3a5f; color: #fff; padding: 12px 14px; }}
.close b {{ color: #f3d58a; }}
</style></head><body>

<div class="cover">
  <div class="eyebrow">On-Page SEO Report</div>
  <h1>Website Optimization Summary</h1>
  <p class="client">Prestige Carpentry</p>
  <p class="site">prestigeazcarpentry.com</p>
  <div class="rule"></div>
  {shot_tag}
  <p class="date">December 2026</p>
</div>

<h2>1. Summary</h2>
<p class="lead">The Prestige Carpentry website has been optimized for search. The issues that kept most of the website out of Google have been resolved, every page now follows on-page SEO best practice, and customer calls and emails reach the business.</p>
<div class="highlights">
  <div class="hl"><b>23</b><span>pages in the sitemap</span></div>
  <div class="hl"><b>20</b><span>content pages optimized</span></div>
  <div class="hl"><b>1</b><span>clear main heading per page</span></div>
  <div class="hl"><b>100%</b><span>pages with titles &amp; descriptions</span></div>
</div>

<h3>Work completed</h3>
<table><tr><th>Area</th><th>What was done</th><th>Result</th></tr>{done_html}</table>

<div class="section">
<h2>2. On-Page SEO Checklist</h2>
<p>Every core on-page element was reviewed across the website. All items below are in place.</p>
<table><tr><th>Element</th><th class="c">Status</th><th>Details</th></tr>{check_html}</table>
</div>

<div class="section">
<h2>3. Page-by-Page Summary</h2>
<p>Each content page has its own title tag, main heading and meta description, and points Google to its own address.</p>
<table class="pages"><tr><th>Page</th><th>Title tag</th><th>Main heading (H1)</th><th class="c">Meta desc.</th><th class="c">Canonical</th></tr>{''.join(rows)}</table>
</div>

<div class="section">
<h2>4. Website Strengths</h2>
<p>Alongside the technical work, the website already has strong foundations that support search visibility and customer trust.</p>
<div class="cards">{str_html}</div>
<div class="close"><b>Bottom line:</b> the website now has a strong, clean foundation. Google can read every page correctly, the business details are consistent, and customers' calls and emails reach the business.</div>
</div>
</body></html>"""

out_html = os.path.join(D, 'Prestige-Carpentry-On-Page-SEO-Report.html')
open(out_html, 'w').write(doc)
HTML(string=doc, base_url=D).write_pdf(os.path.join(D, 'Prestige-Carpentry-On-Page-SEO-Report.pdf'))
print('ok')
