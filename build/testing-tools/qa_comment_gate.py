"""qa_comment_gate.py — Rule 154 (QA lead 2026-12-14): refuse a ticket/defect comment unless its FIRST line is "QA Status: Passed" or
"QA Status: Failed" (optionally after "→" and bold markup), it names a site link and a date, and it carries at least one inline picture
(Jira HTML media node data-type="media", wiki !file.png!, or markdown ![](...)). Exit 0 = may post, 1 = refused (reasons printed).
Usage: python3 build/testing-tools/qa_comment_gate.py <comment.html|.md|.txt>"""
import re, sys, html
raw = open(sys.argv[1], encoding='utf-8').read()
text = html.unescape(re.sub(r'<[^>]+>', '\n', raw)); lines = [l.strip() for l in text.splitlines() if l.strip()]
bad = []
first = re.sub(r'[*_→\->\s]+', ' ', lines[0]).strip() if lines else ''
if not re.match(r'^QA Status: (Passed|Failed)\b', first): bad.append('first line must be "→ QA Status: Passed" or "→ QA Status: Failed" (got: %r)' % (lines[0][:80] if lines else ''))
if not re.search(r'https?://\S+', raw): bad.append('no site link (where it was tested)')
if not re.search(r'\b\d{1,2} (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* 20\d\d\b|\b20\d\d-\d\d-\d\d\b', text): bad.append('no date')
pics = len(re.findall(r'data-type="media"', raw)) + len(re.findall(r'![^!\s|]+\.(?:png|jpe?g)(?:\|[^!]*)?!', raw, re.I)) + len(re.findall(r'!\[[^\]]*\]\([^)]+\)', raw))
if pics == 0: bad.append('no inline annotated picture')
if re.search(r'QA Status: Passed', first) and re.search(r'\(FAILED\)', text): bad.append('says Passed but lists a (FAILED) check')
if bad: print('REFUSED (Rule 154):\n- ' + '\n- '.join(bad)); sys.exit(1)
print(f'OK (Rule 154): status line, link, date, {pics} picture(s)')
