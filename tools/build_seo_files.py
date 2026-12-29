"""Write robots.txt and sitemap.xml from the canonical URL in each built page.
Run after the page builders:  python3 -I tools/build_seo_files.py
"""
import os, re, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
today = datetime.date.today().isoformat()
urls = []
for f in sorted(os.listdir(SITE)):
    if not f.endswith('.html') or f.startswith('_') or f in ('tracer-viewer.html', '404.html'):
        continue
    m = re.search(r'<link rel="canonical" href="([^"]+)"', open(os.path.join(SITE, f), encoding='utf-8').read())
    if m:
        pr = '1.0' if f == 'index.html' else '0.5' if f in ('privacy-policy.html', 'terms-of-use.html') else '0.8'
        urls.append(f'  <url><loc>{m.group(1)}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>')
open(os.path.join(SITE, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(urls) + '\n</urlset>\n')
open(os.path.join(SITE, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {seo.SITE_URL}/sitemap.xml\n')
print(len(urls), 'urls')
