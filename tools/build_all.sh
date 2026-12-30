#!/bin/sh
# Rebuild every page after editing docs/index.html or any builder.  sh tools/build_all.sh
cd "$(dirname "$0")" || exit 1
for b in build_equipment build_about build_lab build_industries build_pulse build_instruments build_legal build_resources build_bruker build_guides build_admin redirects build_404 build_seo_files build_search; do python3 -I $b.py >/dev/null || echo "FAIL $b"; done
