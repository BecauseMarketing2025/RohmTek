# RohmTek website prototype

Redesign prototype for rohmtek.com. Served with GitHub Pages from the `docs/` folder.

## Layout

- `docs/`: the website. `docs/index.html` (the homepage) is the source of truth for the shared header, menus, footer, quote form and styles.
- `tools/`: Python builders that generate every other page from the homepage.

## Editing

1. Edit `docs/index.html`, or the builder for the page you're changing (for example `tools/build_about.py`).
2. Rebuild all pages from the `tools` folder. `build_seo_files` must run last:

   ```bash
   cd tools
   for b in build_equipment build_about build_lab build_industries build_pulse build_instruments build_legal build_resources build_bruker build_seo_files; do python3 -I $b.py >/dev/null || echo FAIL $b; done
   ```

3. Commit and push. GitHub Pages republishes automatically.

## Before launch on rohmtek.com

- `tools/seo.py`: set `NOINDEX = False` and remove the `noindex` meta tags from `docs/index.html` and `docs/tracer-viewer.html`, so search engines can index the site. `SITE_URL` sets the canonical domain.
- Text in [brackets] and grey "headshot to come" images are placeholders.
