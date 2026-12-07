# Trying to prove the "NET 30 card" finding wrong — 7 Dec 2026
- Is it our own data? The customer's stored value was read from the record itself (`/api/customers/view`) on both sides: "NET 30" on Staging (C44601 1790968807095, from an old import, Oct 2026) and "NET 30" on production (ZZ CT NET30 5743, saved through production's own Edit Customer call). Same stored text.
- Is it CSS capitalisation? The card text was read as displayed (innerText). Staging shows "Net 30"; production shows "NET 30"; the production element has text-transform none. A different string is shown, not a styled one.
- Is it the location or the clock? Both sides re-read at a location with the same name ("ZZAUTOTEST Location Empty"), location zone, browser zone and app zone all Asia/Karachi, within one minute (11:05 UTC). Same result as at Staging Heavy Duty - 9919 (America/Edmonton) earlier: still "Net 30".
- Did the PO accept it? SV-11680 has no comments; S11-E2 and its acceptance criterion (read live 7 Dec 2026) say the card shows the stored text "NET 30".
- Duplicate? JQL search of SV for "NET 30"/stored/credit term card in the last 30 days: no ticket about this.
- Result: the finding stands.
