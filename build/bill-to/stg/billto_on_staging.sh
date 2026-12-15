#!/usr/bin/env bash
# billto_on_staging.sh — 15 Dec 2026: is Bill To on Staging yet? No sign-in needed: reads each site's public front-end bundle and counts the Bill To API
# calls ("bill-to-options", "pays-for"). qb1 is the positive control (has Bill To). Usage: bash build/bill-to/stg/billto_on_staging.sh
d=$(mktemp -d); for h in app.staging.shopview.com qb1.qa.shopview.com; do curl -s "https://$h/" -o "$d/$h.html"; js=$(grep -o 'src="/js/index[^"]*\.js"' "$d/$h.html" | head -1 | cut -d'"' -f2)
  curl -s "https://$h$js" -o "$d/$h.js"; v=$(grep -o 'app-version" content="[^"]*' "$d/$h.html" | cut -d'"' -f3)
  echo "$h build=$v bill-to-options=$(grep -c 'bill-to-options' "$d/$h.js") pays-for=$(grep -c 'pays-for' "$d/$h.js")"; done; rm -rf "$d"
