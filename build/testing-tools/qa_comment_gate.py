"""qa_comment_gate.py — Rule 154 (QA lead 2026-12-14) + Rule 162 (2026-12-15): refuse a ticket/defect comment unless its FIRST line is
"QA Status: Passed", "QA Status: Failed" or "QA Status: Blocked" (optionally after "→" and bold markup, optionally followed by the checks it
covers, e.g. "(checks 3, 4 and 5)"), it names a site link and a date, and it carries at least one inline picture (Jira HTML media node
data-type="media", wiki !file.png!, or markdown ![](...)).
Rule 162: ONE STATUS PER COMMENT — a Passed comment may list no (FAILED)/(BLOCKED) check, a Failed comment no (PASSED)/(BLOCKED) check, a
Blocked comment no (PASSED)/(FAILED) check; a Blocked comment must @mention at least one person (Jira mention node, [~accountid] or @Name)
and carry an "Information needed" list.
Exit 0 = may post, 1 = refused (reasons printed).
Usage: python3 build/testing-tools/qa_comment_gate.py <comment.html|.md|.txt>      ·      --selftest (proves the refusals and an accept)"""
import re, sys, html, os, tempfile


def judge(raw):
    text = html.unescape(re.sub(r'<[^>]+>', '\n', raw)); lines = [l.strip() for l in text.splitlines() if l.strip()]
    bad = []
    first = re.sub(r'[*_→\->\s]+', ' ', lines[0]).strip() if lines else ''
    m = re.match(r'^QA Status: (Passed|Failed|Blocked)\b', first)
    if not m: bad.append('first line must be "→ QA Status: Passed", "→ QA Status: Failed" or "→ QA Status: Blocked" (got: %r)' % (lines[0][:80] if lines else ''))
    if not re.search(r'https?://\S+', raw): bad.append('no site link (where it was tested)')
    if not re.search(r'\b\d{1,2} (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* 20\d\d\b|\b20\d\d-\d\d-\d\d\b', text): bad.append('no date')
    pics = len(re.findall(r'data-type="media"', raw)) + len(re.findall(r'![^!\s|]+\.(?:png|jpe?g)(?:\|[^!]*)?!', raw, re.I)) + len(re.findall(r'!\[[^\]]*\]\([^)]+\)', raw))
    if pics == 0: bad.append('no inline annotated picture')
    st = m.group(1) if m else None
    other = {'Passed': ('FAILED', 'BLOCKED'), 'Failed': ('PASSED', 'BLOCKED'), 'Blocked': ('PASSED', 'FAILED')}.get(st, ())
    for o in other:
        if re.search(r'\(%s\b' % o, text): bad.append(f'says {st} but lists a ({o}) check — one status per comment (Rule 162): move it to its own comment')
    if st == 'Blocked':
        if not re.search(r'data-type="mention"|\[~[^\]]+\]|(^|\s)@[A-Z][a-z]+', raw): bad.append('a Blocked comment must @mention the people who can unblock it (Rule 162)')
        if not re.search(r'information needed|what is needed', text, re.I): bad.append('a Blocked comment must carry an "Information needed" list: one complete ask per person (Rule 162)')
    return bad, pics


def selftest():
    pic = '<figure data-type="media-single"><div data-type="media" data-id="x"></div></figure>'
    site = '<p>Retested on https://sv12289.qa.shopview.com, 15 Dec 2026.</p>'
    ment = '<span data-type="mention" data-user-id="1">@Dipesh</span>'
    cases = [
        ('accept Passed', f'<p><strong>→ QA Status: Passed</strong> (checks 1 and 2)</p>{site}<ol><li>a (PASSED)</li></ol>{pic}', True),
        ('accept Blocked', f'<p><strong>→ QA Status: Blocked</strong> (checks 3)</p><p>Checks 1 and 2 have passed QA and are recorded in the comment below.</p>{site}<ol start="3"><li>c (BLOCKED)</li></ol>{pic}<p>Information needed:</p><ul><li>{ment} check 3: ...</li></ul>', True),
        ('refuse mixed Passed+Blocked', f'<p>→ QA Status: Passed</p>{site}<ol><li>a (PASSED)</li><li>b (BLOCKED)</li></ol>{pic}', False),
        ('refuse Blocked with a passed check', f'<p>→ QA Status: Blocked</p>{site}<ol><li>a (PASSED)</li><li>b (BLOCKED)</li></ol>{pic}<p>Information needed:</p>{ment}', False),
        ('refuse Blocked without a mention', f'<p>→ QA Status: Blocked</p>{site}<ol><li>b (BLOCKED)</li></ol>{pic}<p>Information needed: something</p>', False),
        ('refuse Blocked without the asks', f'<p>→ QA Status: Blocked</p>{site}<ol><li>b (BLOCKED)</li></ol>{pic}<p>{ment} please look</p>', False),
        ('refuse no status line', f'<p>Retest done</p>{site}{pic}', False),
        ('refuse no picture', f'<p>→ QA Status: Passed</p>{site}', False),
    ]
    ok = True
    for name, body, want in cases:
        bad, _ = judge(body); got = not bad
        print(('PASS ' if got == want else 'FAIL ') + name + ('' if got == want else f'  — {bad}')); ok &= got == want
    return 0 if ok else 1


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--selftest': sys.exit(selftest())
    raw = open(sys.argv[1], encoding='utf-8').read()
    bad, pics = judge(raw)
    if bad: print('REFUSED (Rules 154/162):\n- ' + '\n- '.join(bad)); sys.exit(1)
    print(f'OK (Rules 154/162): status line, link, date, {pics} picture(s)')
