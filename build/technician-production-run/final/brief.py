#!/usr/bin/env python3
"""brief.py — writes final/JUDGE-BRIEF.md: the one page for helpers who judge pictures, with the tests that need an eye (dry.json) and the first runs of new scripts (firstrun.json) cut into 4 parts of the same amount of work (about: lines for the eye x 2 + number of steps for a first run). Run again after refresh_words.sh."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(H + '/dry.json')); F = set(json.load(open(H + '/firstrun.json'))); C = {c['id']: c for c in json.load(open(H + '/cases.json'))}; W = set(json.load(open(H + '/waitdev.json'))['ids'])
E = {i: len(v['look']) for i, v in D.items() if v['look']}; load = {i: 2 * E.get(i, 0) + (len(C[i]['steps']) if i in F else 0) + 1 for i in set(E) | F}; part = [[], [], [], []]; sm = [0] * 4
for i in sorted(load, key=lambda i: -load[i]): k = sm.index(min(sm)); part[k].append(i); sm[k] += load[i]
T = f'''# Judging the pictures: one page for a helper

**Your job:** look at the pictures of the tests in your part and say, line by line, whether the picture shows what the test expects. You do not run a test, you do not post anything, you change no test and no script.

Folder: `/home/user/Manual-test-Cases/build/technician-production-run`. In every command below `<id>` is a test number.

1. **See what is open:** `TP_ROUND=final1 python3 looks.py <id> <id> …` prints each open line with its number (`step.line`), what the script saw, and the folder of the pictures. No output = nothing open, or the test has not run yet (`final/start.sh --status`).
2. **Look:** `step-<n>.png` in that folder is the screen right after step n (`hold-<n>.png` replaces it for moments that pass quickly). Open it and look for exactly what the expected line says. The full words of the test: `python3 final/show.py <id>`. When the line names an attached picture, open that picture in the test and compare only what the line names.
3. **Write what you saw** (never "ok" or "as expected") into `final/judged-part<k>.json`, k = your part:

       {{"<id>": {{"<step>.<line>": "three blue dots in a row of their own under each opened technician"}}}}

4. **First runs** (marked `*` in your part): the script is new, so check every step once: did the picture show the page, the record and the filter the test names? When all steps are right, add the id to `final/cleared-part<k>.json`: `["<id>", "<id>"]`.
5. **When done:** `python3 final/merge_judged.py`. It joins the four parts into `judged.json` and `cleared.json` and refuses a double entry with other words. The poster takes them with its next round (every 4 minutes).

**A line counts as passed only when** the picture itself shows it, at that step, for the record of this run (the letters after the number, for example `TP-S5-42fa`), at the right location and range. Figures: every digit. Colors, places and sizes: as the line says, no stricter and no looser.

**It does not count as passed** when the picture is cut, still loading, of another record, or you have to assume something. Then write nothing and put the line in your report: `<id> <step.line>: what is on the picture, what is missing`.

**Never judge these yourself; stop and report:** a line marked `fail` by the script · a test that `stopped` · any difference in a figure, a name, an order or a word · a test in `final/hold.json` (it says why) · expected words that cannot be true or that you do not understand · anything that looks wrong on the page although no line asks for it.

Do not touch other parts' files, `results/`, the test system, Jira or Slack. No names of real people and no e-mail addresses in what you write.

**Report at the end:** tests looked at · lines judged · open lines with the reason · anything strange. Time: about 1 to 2 minutes a test.
'''
o = [T, f'## The four parts ({len(E)} tests with lines for an eye, {len(F)} first runs, {len(load)} tests together)', '', '`*` = first run of a new script (point 4) · the number in brackets = lines for the eye · `w` = waits for a developer: look, but it is not posted', '']
for k in range(4): o += [f'### Part {k + 1}: {len(part[k])} tests, {sum(E.get(i, 0) for i in part[k])} lines for the eye, {sum(i in F for i in part[k])} first runs', '', ' · '.join(f"{i}{'*' if i in F else ''}{'w' if i in W else ''}{f' ({E[i]})' if i in E else ''}" for i in sorted(part[k])), '']
open(H + '/JUDGE-BRIEF.md', 'w').write('\n'.join(o)); print('parts', [len(p) for p in part], 'work', sm)
