"""Old rohmtek.com addresses -> their page on the new site. Single source for every redirect file.
    python3 -I tools/redirects.py     (writes docs/_redirects and launch/*)
"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
# (old path, new path, status of the old address, why)
MAP = [
    ('/equipment-rentals/bruker-tracer-5g/', '/bruker-tracer-5g.html', 'Live page', 'Same instrument'),
    ('/equipment-rentals/bruker-s1-titan/', '/bruker-s1-titan.html', 'Live page', 'Same instrument'),
    ('/equipment-rentals/bruker-ctx/', '/bruker-ctx.html', 'Live page', 'Same instrument'),
    ('/equipment-rentals/bruker-alpha-ii/', '/bruker-alpha-ii.html', 'Live page', 'Same instrument'),
    ('/equipment-rentals/olympus-vanta-m/', '/olympus-vanta-m.html', 'Live page', 'Same instrument'),
    ('/equipment-rentals/thermo-niton-xl3t-goldd/', '/thermo-niton-xl3t-goldd.html', 'Live page', 'Same instrument'),
    ('/equipment-rentals/ner-tinyperm3/', '/ner-tinyperm3.html', 'Live page', 'Same instrument'),
    ('/equipment-rentals/equotip-piccolo-2-bambino-2/', '/equotip-piccolo-2.html', 'Live page', 'Same instrument'),
    ('/equipment-rentals/', '/equipment.html', 'Live page', 'Rental catalog'),
    ('/rentals/', '/equipment.html', 'Live page', 'Rental landing page, now the catalog'),
    ('/lab-service/', '/lab.html', 'Live page', 'Lab services'),
    ('/industries-served/', '/industries.html', 'Live page', 'Industries'),
    ('/industries-served-old/', '/industries.html', 'Live page', 'Old copy of Industries'),
    ('/about-us/', '/about.html', 'Live page', 'About'),
    ('/contact-us/', '/#quote', 'Live page', 'Contact details and quote form'),
    ('/privacy-policy/', '/privacy-policy.html', 'Live page', 'Same policy'),
    ('/terms-of-use/', '/terms-of-use.html', 'Live page', 'Same terms'),
    ('/category/uncategorized/', '/resources.html', 'WordPress archive', 'Empty blog archive'),
    ('/author/bre_admin_rohmtek/', '/about.html', 'WordPress archive', 'Author archive'),
    ('/author/admin/', '/about.html', 'Past address', 'Author archive'),
    ('/feed/', '/resources.html', 'WordPress feed', 'Blog feed'),
    ('/contact/', '/#quote', 'Past address', 'Earlier contact page'),
    ('/lab-services/', '/lab.html', 'Past address', 'Earlier lab page'),
    ('/equipment-and-rentals/', '/equipment.html', 'Past address', 'Earlier rentals page'),
    ('/careers/', '/about.html', 'Past address', 'Earlier careers page'),
    ('/hello-world/', '/resources.html', 'Past address', 'WordPress sample post'),
]
if __name__ == '__main__':
    for _, new, *_x in MAP:
        f = new.split('#')[0].strip('/') or 'index.html'
        assert os.path.exists(os.path.join(ROOT, 'docs', f)), new
    os.makedirs(os.path.join(ROOT, 'launch'), exist_ok=True)
    w = lambda p, t: open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(t)
    # Netlify / Cloudflare Pages read this file from the site folder
    w('docs/_redirects', ''.join(f'{p} {n} 301\n' for o, n, *_x in MAP for p in (o, o.rstrip('/'))))
    w('launch/redirects-apache.htaccess', '# Paste into .htaccess at the site root\nErrorDocument 404 /404.html\nRewriteEngine On\n' + ''.join(f'RewriteRule ^{o.strip("/")}/?$ {n} [R=301,L,NE]\n' for o, n, *_x in MAP))
    w('launch/redirects-nginx.conf', '# Nginx, or WP Engine > Redirect rules (source and destination columns)\nerror_page 404 /404.html;\n' + ''.join(f'rewrite ^{o.rstrip("/")}/?$ {n} permanent;\n' for o, n, *_x in MAP))
    with open(os.path.join(ROOT, 'launch', 'redirects.csv'), 'w', newline='', encoding='utf-8') as f:
        c = csv.writer(f); c.writerow(['Old address', 'New address', 'Type', 'Old address status', 'Why']); c.writerow(['https://rohmtek.com/', 'https://rohmtek.com/', 'No change', 'Live page', 'Homepage'])
        for o, n, s, y in MAP: c.writerow(['https://rohmtek.com' + o, 'https://rohmtek.com' + n, '301 permanent', s, y])
    print(len(MAP), 'redirects')
