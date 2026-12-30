# Judging the pictures: one page for a helper

**Your job:** look at the pictures of the tests in your part and say, line by line, whether the picture shows what the test expects. You do not run a test, you do not post anything, you change no test and no script.

Folder: `/home/user/Manual-test-Cases/build/technician-production-run`. In every command below `<id>` is a test number.

1. **See what is open:** `TP_ROUND=final1 python3 looks.py <id> <id> …` prints each open line with its number (`step.line`), what the script saw, and the folder of the pictures. No output = nothing open, or the test has not run yet (`final/start.sh --status`).
2. **Look:** `step-<n>.png` in that folder is the screen right after step n (`hold-<n>.png` replaces it for moments that pass quickly). Open it and look for exactly what the expected line says. The full words of the test: `python3 final/show.py <id>`. When the line names an attached picture, open that picture in the test and compare only what the line names.
3. **Write what you saw** (never "ok" or "as expected") into `final/judged-part<k>.json`, k = your part:

       {"<id>": {"<step>.<line>": "three blue dots in a row of their own under each opened technician"}}

4. **First runs** (marked `*` in your part): the script is new, so check every step once: did the picture show the page, the record and the filter the test names? When all steps are right, add the id to `final/cleared-part<k>.json`: `["<id>", "<id>"]`.
5. **When done:** `python3 final/merge_judged.py`. It joins the four parts into `judged.json` and `cleared.json` and refuses a double entry with other words. The poster takes them with its next round (every 4 minutes).

**A line counts as passed only when** the picture itself shows it, at that step, for the record of this run (the letters after the number, for example `TP-S5-42fa`), at the right location and range. Figures: every digit. Colors, places and sizes: as the line says, no stricter and no looser.

**It does not count as passed** when the picture is cut, still loading, of another record, or you have to assume something. Then write nothing and put the line in your report: `<id> <step.line>: what is on the picture, what is missing`.

**Never judge these yourself; stop and report:** a line marked `fail` by the script · a test that `stopped` · any difference in a figure, a name, an order or a word · a test in `final/hold.json` (it says why) · expected words that cannot be true or that you do not understand · anything that looks wrong on the page although no line asks for it.

Do not touch other parts' files, `results/`, the test system, Jira or Slack. No names of real people and no e-mail addresses in what you write.

**Report at the end:** tests looked at · lines judged · open lines with the reason · anything strange. Time: about 1 to 2 minutes a test.

## The four parts (74 tests with lines for an eye, 95 first runs, 155 tests together)

`*` = first run of a new script (point 4) · the number in brackets = lines for the eye · `w` = waits for a developer: look, but it is not posted

### Part 1: 39 tests, 43 lines for the eye, 24 first runs

10006200 (2) · 10006206* · 10006298* · 10006302 (4) · 10006309* · 10006363* · 10006415* · 10006430 (3) · 10006431 (4) · 10006437 (4) · 10006438 (1) · 10006441 (1) · 10006456 (3) · 10006459 (3) · 10006468 (3) · 10006473 (2) · 10006483 (1) · 10008057* · 10008060 (2) · 10008063 (2) · 10008088 (4) · 10008146* · 10008396* · 10008580* · 10008583* · 10008586* (1) · 10008588* · 10008599* (1) · 10008600* · 10008605* · 10008609* · 10008612* (2) · 10008613* · 10008616* · 10008617* · 10008622* · 10008628* · 10008647* · 10008848*

### Part 2: 39 tests, 46 lines for the eye, 25 first runs

10006229* · 10006254* · 10006266* · 10006270* · 10006289* · 10006301* · 10006307 (1) · 10006350* · 10006378* (2) · 10006389 (2) · 10006395* (3) · 10006399* · 10006407 (1) · 10006412* · 10006433 (3) · 10006435 (4) · 10006442 (1) · 10006445 (2) · 10006446 (3) · 10006447* (4) · 10006450 (2) · 10006458* (4) · 10006461 (3) · 10006463 (1) · 10006474 (3) · 10006479 (3) · 10006481 (2) · 10008065* · 10008096* · 10008147* · 10008579* · 10008581* · 10008594* · 10008598* · 10008603* · 10008619* · 10008621* · 10008624* · 10008651* (2)

### Part 3: 39 tests, 53 lines for the eye, 24 first runs

10006238* · 10006345* · 10006375 (1) · 10006379* (1) · 10006385* · 10006396 (1) · 10006428 (3) · 10006429 (3) · 10006439 (2) · 10006443 (4) · 10006444 (5) · 10006448* (3) · 10006451 (1) · 10006457 (2) · 10006460 (3) · 10006462 (4) · 10006465 (2) · 10006467 (3) · 10006469* (2) · 10006470 (1) · 10008076* · 10008087 (3) · 10008148* · 10008161* (6) · 10008590* · 10008591* · 10008601* · 10008602* · 10008606* · 10008608* · 10008610* (3) · 10008615* · 10008618* · 10008620* · 10008623* · 10008625* · 10008627* · 10008629* · 10008650*

### Part 4: 38 tests, 39 lines for the eye, 22 first runs

10006211* · 10006212* · 10006282* · 10006283* · 10006319* (1) · 10006340 (3) · 10006390 (2) · 10006392 (2) · 10006426 (2) · 10006427 (5) · 10006432 (2) · 10006436 (2) · 10006449 (2) · 10006453 (1) · 10006455 (1) · 10006464 (2) · 10006466 (2) · 10008059 (3) · 10008062 (5) · 10008089 (3) · 10008090 (1) · 10008159* · 10008405* · 10008582* · 10008584* · 10008585* · 10008587* · 10008589* · 10008595* · 10008596* · 10008597* · 10008604* · 10008607* · 10008611* · 10008614* · 10008626* · 10008648* · 10008649*
