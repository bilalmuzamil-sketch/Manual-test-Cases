# In flight — every open piece of work (Rule 172)

A new message adds a row before the work starts. A row leaves only when its result has been told to the QA lead.

| # | Asked (UTC) | What | State | Next step |
|---|---|---|---|---|
| 4 | 24 Dec 14:19 | Be ready for Staging | everything ready; no setting needed for Ship To (his answer 24 Dec) | wait for his word on the deploy; then STAGING-READY.md |
| 6 | 25 Dec 09:01 | 336 Passed Ship To tests re-run on the new test-site version v26.52.3-b97a067 | running (4 lanes) | read results, look at every difference, report; post only what changed |
| 8 | 25 Dec 09:36 | His words: "Once yoi are done with these 4 tickets. See if any test. Ases still require to be fixed" | checked; four kinds of corrections found, his yes asked (W38) | check every Ship To test for wording that still needs correcting (Rules 114/137/153/171), list to him, ask |
| 9 | 25 Dec 10:35 | His yes: "yes, make all four corrections and mark C10005833 as Passed after retesting them after correction to 100% ensure that the correction did not break anything and make it a permanent rule …" | 10:58 UTC: C10005833 Passed and posted; Rule 173 recorded; corrected tests run literally (tag lb, 4 lanes), 28 of 82 written; window sentence now says "each time it opens" | when lb is done: `run70/apply_passed.py lb --apply`, gate record + --check, then `edit_1225b.py` (11 tests with gaps beyond his yes: run literally, ask him), rest of the re-run (rgC), `stamp_1225.py --apply`, snapshot compare, report |
