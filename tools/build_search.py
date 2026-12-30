"""Write docs/search-index.js, the data behind the site search popup, from the finished pages.
Runs last in build_all.sh, so edited copy is searchable after every rebuild.
Leaves out the quote form, hidden template copies, design notes and [bracketed] placeholders.
Products are matched to the live list in the browser: hidden or removed ones drop out, new ones are added there.
"""
import glob, html, json, os, re
from html.parser import HTMLParser

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
VOID = set('area base br col embed hr img input link meta source track wbr'.split())
SKIP = set('script style svg dialog template button form video nav select figure'.split())


class Node:
    def __init__(self, tag, attrs, parent=None):
        self.tag, self.a, self.kids, self.parent = tag, dict(attrs), [], parent

    def walk(self):
        for k in self.kids:
            if isinstance(k, Node):
                yield k
                yield from k.walk()

    def has(self, c):
        return c in (self.a.get('class') or '').split()

    def first(self, *tags):
        return next((n for n in self.walk() if n.tag in tags), None)

    def text(self, skip=()):
        out = []
        for k in self.kids:
            if isinstance(k, str):
                out.append(k)
            elif k in skip or k.tag in SKIP or k.has('note') or k.has('soon-ov') or k.has('arr') or k.a.get('aria-hidden') == 'true':
                continue
            else:
                t = k.text(skip)
                out.append(t if k.tag in ('sub', 'sup') else f' {t} ')
        return ''.join(out)


class Tree(HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=True)
        self.root = self.cur = Node('root', [])
        self.feed(src)

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n.parent and n.tag != tag:
            n = n.parent
        if n.parent:
            self.cur = n.parent

    def handle_data(self, d):
        self.cur.kids.append(d)


def tidy(t):
    t = re.sub(r'\[[^\]]*\]', ' ', t or '')
    t = re.sub(r'(?<!\S)[01]\d( / \d\d)?(?!\S)|→', ' ', t)  # step numbers and arrows
    t = re.sub(r'\s+', ' ', t)
    return re.sub(r' ([.,;:!?)”’])', r'\1', t).replace('( ', '(').strip()


def txt(n, skip=()):
    return tidy(n.text(skip)) if n else ''


def read(f):
    return open(os.path.join(SITE, f), encoding='utf-8').read()


home = read('index.html')
# plain names for sections, as the menus use them ("X-ray Diffraction (XRD)" instead of the section's headline)
LABEL = {}
for u, l in re.findall(r'<a href="([\w-]+\.html#[\w-]+)">([^<]+)</a>', home[home.index('<main') - 60000 if home.index('<main') > 60000 else 0:home.index('<main')]):
    LABEL.setdefault(u, html.unescape(l).strip())
PDP = dict(re.findall(r"(\w+):'([\w-]+\.html)'", re.search(r'const PDP=\{.*?\}', home).group(0)))
OWN = {v: k for k, v in PDP.items()}
items, faqs = [], {}


def add(g, t, x, u, **kw):
    t = re.sub(r'(?<!\.)\.$', '', t) if t.count('.') == 1 else t
    if t:
        items.append({'g': g, 't': t, 'x': x, 'u': u, **{k: v for k, v in kw.items() if v}})


def faq(q, a, u, crumb='', p=''):
    """The same question often sits on several pages: keep one per distinct answer."""
    if q and a and (q, a) not in faqs:
        faqs[q, a] = dict(g='faq', t=q, x=a, u=u, c=crumb, **({'p': p} if p else {}))
    elif (q, a) in faqs and p != faqs[q, a].get('p', ''):
        faqs[q, a].pop('p', None)
        faqs[q, a]['c'] = 'Instrument rentals'


GROUP = {'lab.html': 'lab', 'industries.html': 'ind', 'pulse.html': 'pulse', 'about.html': 'co', 'bruker.html': 'inst', 'index.html': 'co'}
CRUMB = {'lab.html': 'Lab services', 'industries.html': 'Industries', 'pulse.html': 'Pulse Data', 'about.html': 'About', 'bruker.html': 'Bruker', 'index.html': 'RohmTek', 'equipment.html': 'Rentals'}
DROP = {'quote', 'finder', 'events', 'resources', 'related', 'top'}
ONLY = {'index.html': {'why', 'process'}, 'equipment.html': set()}
order = ['lab.html', 'about.html', 'equipment.html', 'index.html', 'industries.html', 'pulse.html', 'bruker.html', *OWN] + sorted(os.path.basename(f) for f in glob.glob(SITE + '/guide-*.html'))

KW = {'lab.html#xrd': 'clay mineralogy minerals crystal', 'lab.html#elemental': 'elements chemistry', 'lab.html#toc': 'carbon organic', 'lab.html#micro': 'microscope SEM thin section', 'lab.html#process': 'send ship samples turnaround', 'pulse.html#modules': 'data portal software'}
NAMED = {'lab.html#methods': 'All lab methods', 'lab.html#physical': 'Physical properties: permeability, porosity, hardness', 'lab.html#micro': 'Microscopy and petrography', 'lab.html#expertise': 'Expert interpretation and consulting',
         'lab.html#process': 'How lab services work', 'about.html#story': 'Our mission and values', 'about.html#name': 'Our name: say it like “Rome”', 'about.html#journey': 'The RohmTek journey', 'about.html#team': 'Team & credentials',
         'about.html#cases': 'Case studies', 'index.html#why': 'Why RohmTek', 'index.html#process': 'Our proven process'}

for f in order:
    src = read(f)
    root = Tree(src[src.index('<main'):src.index('</main>')]).root
    pid, guide = OWN.get(f, ''), f.startswith('guide-')
    h1 = root.first('h1')
    page = txt(h1)
    main = root.first('main') or root
    for n in main.kids:  # hidden template copies the shared script needs
        if isinstance(n, Node) and 'hidden' in n.a:
            n.kids = []
    for s in [n for n in main.walk() if n.tag == 'section' and n.a.get('id')]:
        sid = s.a['id']
        url = f'{f}#{sid}'
        qs = [n for n in s.walk() if n.tag == 'details'] + [n for n in s.walk() if n.tag == 'article' and n.a.get('role') == 'tabpanel']
        for q in qs:
            h = q.first('summary', 'h3')
            faq(txt(h), txt(q, (h, q.first('small'))), url, page if guide else CRUMB.get(f, ''), pid)
        if sid in DROP or 'faq' in sid or (f in ONLY and sid not in ONLY[f]):
            continue
        h = s.first('h2')
        eye = next((n for n in s.walk() if n.has('eyebrow')), None)
        head, body, kw = txt(h), txt(s, (h, eye, *qs, *[n for n in s.walk() if n.has('tag') or n.has('btn') or n.has('txt-link') or (n.tag == 'a' and '→' in n.text())])), txt(eye)
        if pid:
            if sid == 'overview':
                add('own', pid, body, f, p=pid)
            else:
                add('inst', {'specs': 'Specifications', 'apps': 'Applications'}.get(sid, head), body, url, p=pid, sub=1)
        elif guide:
            add('guide', head or 'Key takeaways', body, url, c=page)
        else:
            t = LABEL.get(url) or (kw if f == 'industries.html' else '') or NAMED.get(url) or head
            t = {'pulse.html#how': 'How Pulse works', 'pulse.html#fleet': 'Pulse fleet map'}.get(url, t)
            if f == 'industries.html' and sid in ('overview', 'fit'):
                t = head
            add(GROUP[f], t, (head + ' ' if head != t else '') + body, url, c=CRUMB[f], k=' '.join(x for x in (kw if kw != t else '', KW.get(url, '')) if x))

items += list(faqs.values())

# the five services and the resource library (spec sheets are covered by the instruments)
m = home[home.index('id="services"'):home.index('id="equipment"')]
SERVICE = {'Equipment Rentals': 'equipment.html', 'Laboratory Services': 'lab.html', 'Pulse Data Delivery': 'pulse.html', 'Bruker Instrument Sales': 'bruker.html#ways', 'Service, Calibration & Support': 'index.html#services'}
for h3, rest in re.findall(r'<h3[^>]*>(.*?)</h3>(.*?)(?=<h3|</section>)', m, re.S):
    t = tidy(html.unescape(re.sub(r'<[^>]+>', ' ', h3)))
    p = re.search(r'<p[^>]*>(.*?)</p>', rest, re.S)
    add('co', t, tidy(html.unescape(re.sub(r'<[^>]+>', ' ', p.group(1)))) if p else '', SERVICE[t], c='What we do')
rs = read('resources.html')
at = rs.index('[{"t": "guide"')
KIND = {'guide': 'Guide', 'explainer': 'Quick answer', 'tool': 'Interactive tool', 'video': 'Short clip', 'case': 'Case study'}
for r in json.JSONDecoder().raw_decode(rs[at:])[0]:
    if r['t'] in KIND and not any(q == r['title'] for q, _ in faqs):
        add('guide', r['title'], r['d'], r['href'], c=KIND[r['t']] + (' · Coming soon' if r.get('soon') else ''), i=r['img'], top=1)

# team: each card opens the person's bio
at = home.index('const BIOS=') + 11
for k, b in json.JSONDecoder().raw_decode(home[at:])[0].items():
    body = b.get('body', '')
    body = ' '.join(body) if isinstance(body, list) else str(body)
    add('co', b['name'], tidy(html.unescape(re.sub(r'<[^>]+>', ' ', ' '.join([b['role'] + '.', *b.get('facts', []), b.get('lead', ''), body])))), 'about.html#team', c='Team · ' + b['role'], i=b['img'], bio=k)
add('co', 'Request a quote', 'Tell us what you need. A specialist will follow up. Contact RohmTek about rentals, lab services, purchases, pricing and availability.', '#quote', c='Contact', k='contact email price cost quote availability')
add('co', 'Call RohmTek: 713-485-6939', 'Houston, TX. Speak with a specialist.', 'tel:+17134856939', c='Contact', k='contact phone number call office address location')
for f, t in (('privacy-policy.html', 'Privacy Policy'), ('terms-of-use.html', 'Terms of Use')):
    src = read(f)
    root = Tree(src[src.index('<main'):src.index('</main>')]).root
    add('co', t, txt(next(n for n in root.walk() if n.tag == 'main'), [n for n in root.walk() if 'hidden' in n.a or n.a.get('id') in DROP]), f, c='Legal')

out = json.dumps(items, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
open(os.path.join(SITE, 'search-index.js'), 'w', encoding='utf-8').write('/* made by tools/build_search.py: do not edit */\nwindow.RT_SEARCH=' + out + ';\n')
print(len(items), 'entries,', len(out) // 1024, 'KB')
