#!/bin/bash
# shops.sh — the three brand-new shops of 10006205, 10008407 and 10006198 on Staging, as final/shops.sh does on the test site; own keys (sa, sb, sc), so the sign-ins of the test-site shops stay.
HERE="$(cd "$(dirname "$0")" && pwd)"; L="$HERE/lane.sh"; T=${SHOPTAG:-s$(date -u +%d)}
one() { K=$1; N=$2; export KEY=$K LOC="$N$T Location" CO="$N$T Organization" DEP="$N$T Department"; [ -f /tmp/qa-cookies/tpns-$K-ready ] && return; for i in 1 2; do "$L" shop-$K-make tests/81-shop-make.spec.ts && [ -s /tmp/qa-cookies/tpns-$K-link.txt ] && break; done; "$L" shop-$K-accept tests/82-shop-accept.spec.ts && "$L" shop-$K-loc tests/83-shop-loc.spec.ts && { [ "$K" != sb ] || PART=dept,clock "$L" shop-$K-clock tests/85-shop-clock.spec.ts; } && touch /tmp/qa-cookies/tpns-$K-ready; }
one sa TP-S1-15; one sb TP-S11-30; one sc TP-S1-2; ls /tmp/qa-cookies/tpns-s?-ready 2>/dev/null | wc -l
