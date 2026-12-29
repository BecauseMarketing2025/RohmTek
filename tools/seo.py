"""Shared SEO layer: head tags, JSON-LD, image attributes, sitemap.

Used by sitekit.build() for inner pages and by the homepage patch.
Set SITE_URL to the live domain before launch; every canonical, og:url,
sitemap entry and schema URL is built from it.
"""
import json, os, re, html as H

SITE_URL = 'https://rohmtek.com'          # live domain (no trailing slash)
HERE = os.path.dirname(os.path.abspath(__file__))
DIMS = json.load(open(os.path.join(HERE, 'img_dims.json')))
OG_IMAGE = '/img/og-default.jpg'           # 1200x630 share image

ORG = {
    '@type': ['Organization', 'LocalBusiness'], '@id': SITE_URL + '/#org', 'name': 'RohmTek',
    'url': SITE_URL + '/', 'logo': SITE_URL + '/img/logo-color.png',
    'telephone': '+1-713-485-6939', 'email': 'info@rohmtek.com',
    'image': SITE_URL + '/img/og/home.jpg',
    'address': {'@type': 'PostalAddress', 'streetAddress': '6721 Portwest Dr. #100', 'postalCode': '77024', 'addressLocality': 'Houston', 'addressRegion': 'TX', 'addressCountry': 'US'},
}


def url(path):
    return SITE_URL + path


def path_for(fname):
    return '/' if fname == 'index.html' else '/' + fname


def trim_desc(d, n=158):
    """Keep whole sentences up to n chars; fall back to a word boundary."""
    d = re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', '', d))).strip()
    if len(d) <= n:
        return d
    out = ''
    for s in re.split(r'(?<=[.!?])\s+', d):
        if len(out) + len(s) + 1 > n:
            break
        out = (out + ' ' + s).strip()
    if len(out) >= 110:
        return out
    cut = d[:n - 1].rsplit(' ', 1)[0].rstrip(',;:–—- ')
    return cut + '…'


def ld(obj):
    obj = dict(obj)
    obj.setdefault('@context', 'https://schema.org')
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + '</script>'


def crumbs_ld(main, here_url):
    m = re.search(r'<nav class="crumbs"[^>]*>(.*?)</nav>', main, re.S)
    if not m:
        return ''
    items = [(path_for(h), re.sub('<[^>]+>', '', t)) for h, t in re.findall(r'<a href="([^"#]+)">(.*?)</a>', m.group(1))]
    cur = re.search(r'aria-current="page">(.*?)<', m.group(1))
    if cur:
        items.append((None, cur.group(1)))
    lst = [{'@type': 'ListItem', 'position': i + 1, 'name': H.unescape(n), 'item': url(p) if p else here_url}
           for i, (p, n) in enumerate(items)]
    return ld({'@type': 'BreadcrumbList', 'itemListElement': lst})


# Staging copy on GitHub Pages: keep it out of search results. Set to False when the site goes live on rohmtek.com.
NOINDEX = True
ROBOTS = '<meta name="robots" content="noindex">\n' if NOINDEX else ''


def og_image(path):
    """Share card for a page: docs/img/og/<page>.jpg (tools/build_og.py), else the site card."""
    name = path.strip('/').split('/')[-1].replace('.html', '') or 'home'
    return f'/img/og/{name if os.path.exists(os.path.join(HERE, "..", "docs", "img", "og", name + ".jpg")) else "home"}.jpg'


def head_tags(path, title, desc, extra_ld=()):
    u = url(path)
    OG_IMAGE = og_image(path)
    t, d = H.escape(title, quote=True), H.escape(trim_desc(desc), quote=True)
    return ('<!--seo-->\n' + ROBOTS +
            f'<title>{t}</title>\n<meta name="description" content="{d}">\n'
            f'<link rel="canonical" href="{u}">\n'
            '<link rel="icon" type="image/png" href="img/icon.png"><link rel="apple-touch-icon" href="img/icon.png">\n'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="RohmTek">'
            f'<meta property="og:title" content="{t}"><meta property="og:description" content="{d}">'
            f'<meta property="og:url" content="{u}"><meta property="og:image" content="{url(OG_IMAGE)}">'
            '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta property="og:image:alt" content="{t}">\n'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}">'
            f'<meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{url(OG_IMAGE)}">\n'
            + ld(ORG) + ''.join(extra_ld) + '\n<!--/seo-->')


IMG = re.compile(r'<img\b[^>]*>')


def img_pass(page, eager_from, eager_to):
    """width/height from the real file (stops layout jumps) and lazy loading,
    except for the logo and images in the first screen [eager_from, eager_to)."""
    def fix(m):
        tag = m.group(0)
        if '${' in tag:
            return tag
        src = re.search(r'src="([^"]+)"', tag)
        src = src.group(1) if src else ''
        add = ''
        if 'width=' not in tag and src in DIMS:
            w, h = DIMS[src]
            add += f' width="{w}" height="{h}"'
        eager = eager_from <= m.start() < eager_to or 'logo' in src or 'logo' in tag
        if 'loading=' not in tag and not eager:
            add += ' loading="lazy" decoding="async"'
        name = os.path.basename(src)
        if 'srcset=' not in tag and src.startswith('img/') and os.path.exists(os.path.join(HERE, '..', 'docs', 'img', 'm', name)):
            # phones get the 900px copy (img/m/); wider screens keep the full photo
            add += f' srcset="img/m/{name} 900w, {src} {DIMS[src][0] if src in DIMS else 1600}w" sizes="(max-width:700px) 300px, 1600px"'
        if not add:
            return tag
        return tag[:-2] + add + ' />' if tag.endswith('/>') else tag[:-1] + add + '>'
    return IMG.sub(fix, page)


# The homepage (docs/index.html) is a full HTML document so GitHub Pages can serve it as-is.
# Builders slice shared parts from it, so they read it through home_source(), which drops that shell.
HOME_OPEN = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
             '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n')
HOME_MID, HOME_CLOSE = '\n</head>\n<body class="home">\n', '\n</body>\n</html>\n'


def home_source(site):
    s = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
    if s.startswith(HOME_OPEN):
        assert s.count(HOME_MID) == 1 and s.endswith(HOME_CLOSE), 'unexpected homepage shell'
        s = s[len(HOME_OPEN):-len(HOME_CLOSE)].replace(HOME_MID, '\n', 1) + '\n'
    return s
