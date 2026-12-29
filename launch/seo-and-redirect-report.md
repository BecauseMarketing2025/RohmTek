# RohmTek: redirect and SEO report

29 December 2026. Preview: https://becausemarketing2025.github.io/RohmTek/

## 1. Redirects

rohmtek.com was checked through its sitemap, WordPress's public page index, every internal link, and the Wayback Machine. It has 18 live pages and no blog posts. The homepage keeps its address; the other 17 pages each have a new home.

### Live pages

| Old address | New address | Match |
|---|---|---|
| `/equipment-rentals/bruker-tracer-5g/` | `/bruker-tracer-5g.html` | Same instrument |
| `/equipment-rentals/bruker-s1-titan/` | `/bruker-s1-titan.html` | Same instrument |
| `/equipment-rentals/bruker-ctx/` | `/bruker-ctx.html` | Same instrument |
| `/equipment-rentals/bruker-alpha-ii/` | `/bruker-alpha-ii.html` | Same instrument |
| `/equipment-rentals/olympus-vanta-m/` | `/olympus-vanta-m.html` | Same instrument |
| `/equipment-rentals/thermo-niton-xl3t-goldd/` | `/thermo-niton-xl3t-goldd.html` | Same instrument |
| `/equipment-rentals/ner-tinyperm3/` | `/ner-tinyperm3.html` | Same instrument |
| `/equipment-rentals/equotip-piccolo-2-bambino-2/` | `/equotip-piccolo-2.html` | Same instrument |
| `/equipment-rentals/` | `/equipment.html` | Rental catalog |
| `/rentals/` | `/equipment.html` | Rental landing page, now the catalog |
| `/lab-service/` | `/lab.html` | Lab services |
| `/industries-served/` | `/industries.html` | Industries |
| `/industries-served-old/` | `/industries.html` | Old copy of Industries |
| `/about-us/` | `/about.html` | About |
| `/contact-us/` | `/#quote` | Contact details and quote form |
| `/privacy-policy/` | `/privacy-policy.html` | Same policy |
| `/terms-of-use/` | `/terms-of-use.html` | Same terms |

### Archives and older addresses

| Old address | New address | What it was |
|---|---|---|
| `/category/uncategorized/` | `/resources.html` | Empty blog archive |
| `/author/bre_admin_rohmtek/` | `/about.html` | Author archive |
| `/author/admin/` | `/about.html` | Author archive |
| `/feed/` | `/resources.html` | Blog feed |
| `/contact/` | `/#quote` | Earlier contact page |
| `/lab-services/` | `/lab.html` | Earlier lab page |
| `/equipment-and-rentals/` | `/equipment.html` | Earlier rentals page |
| `/careers/` | `/about.html` | Earlier careers page |
| `/hello-world/` | `/resources.html` | WordPress sample post |

Any other address shows the new 404 page.

### At launch

- Load the redirects on the live server. Ready-made files: `redirects-apache.htaccess`, `redirects-nginx.conf`, `redirects.csv`, and `docs/_redirects` for Netlify or Cloudflare. On the preview, the 404 page forwards old addresses itself; that is a backup, not a replacement for server redirects.
- The redirects have been tested on the preview for About and Bruker CTX, not on the live server.
- Old image addresses under `/wp-content/uploads/` are not redirected.
- Check Google Search Console and Google Ads for addresses this crawl could not see, such as ad landing pages.

## 2. Speed (Google PageSpeed Insights, homepage)

| | Before | After |
|---|---|---|
| Mobile performance | 55 | 95 |
| Desktop performance | 71 | 99 |
| Main content visible, slow mobile | 15.2 s | 2.6 s |
| Mobile accessibility | 99 | 100 |
| Mobile best practices | 100 | 100 |
| SEO | 66 | 66 |

The SEO score is held at 66 by one failed check: the preview is deliberately hidden from Google. Every other automated SEO check passed.

## 3. SEO audit

| Area | Found | Now |
|---|---|---|
| Page weight | Videos embedded in the homepage and Pulse files | Loaded as separate files; homepage file 3.2 MB to 0.5 MB |
| Phone photos | Phones downloaded full-size photos | 40 photos have a phone-size copy, about 62% lighter |
| Titles | Several too short or too long | Rewritten around search terms, under 60 characters |
| Descriptions | Many cut off mid-sentence | Rewritten as complete sentences |
| Social sharing | Most pages shared one hard-hat photo | 20 branded 1200x630 cards; the legal pages use the homepage card |
| Main headings | Label and title ran together | Separated |
| Heading order | Menu and footer labels counted as headings | Fixed |
| Business data for Google | No street address | Full address, marked as a local business |
| Page addresses | Instrument pages pointed Google to the old addresses | Each points to its own new address |
| Broken image | TinyPerm3 "in use" photo | Fixed |
| Internal links, image descriptions | No broken links, none missing | No change needed |

## 4. Launch checklist

1. Turn off the "hide from Google" setting (`NOINDEX` in `tools/seo.py`), then rebuild.
2. Load the redirects.
3. Move the Google Ads conversion tag and any other tracking across from the current site.
4. Submit `sitemap.xml` in Google Search Console.
5. Turn on long browser caching for images and video on the live server.
