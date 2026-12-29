"""qa_comment_gate.py — Rule 154 (QA lead 2026-12-14) + Rule 162 (2026-12-15): refuse a ticket/defect comment unless its FIRST line is
"QA Status: Passed", "QA Status: Failed" or "QA Status: Blocked" (optionally after "→" and bold markup, optionally followed by the checks it
covers, e.g. "(checks 3, 4 and 5)"), it names a site link and a date, and it carries at least one inline picture (Jira HTML media node
data-type="media", wiki !file.png!, or markdown ![](...)).
Rule 162: ONE STATUS PER COMMENT — a Passed comment may list no (FAILED)/(BLOCKED) check, a Failed comment no (PASSED)/(BLOCKED) check, a
Blocked comment no (PASSED)/(FAILED) check; a Blocked comment must @mention at least one person (Jira mention node, [~accountid] or @Name)
and carry an "Information needed" list.
Exit 0 = may post, 1 = refused (reasons printed).
17 Dec 2026 (QA lead, Rule 154 amendment): every "(PASSED)" must be BOLD GREEN in the Jira HTML —
<strong><span style="color: #36b37e">(PASSED)</span></strong> — and pictures go in ONLY through addOrEditJiraIssueComment's inlineFileId
(a hand-built media node with an upload id is NOT attached to the issue: SV-14207, 17 Dec). So the gate REFUSES a hand-built media node
(data-type="media" with a data-id) in a draft that has not been posted, unless --edit-of-posted is given (moving media that is already attached),
and counts --inline-files N as the pictures that will be appended.
After posting, read the issue's attachment list back: it must hold every picture.
Rule 170 (24 Dec 2026): a Failed comment must @mention the developer; --half-fixed also wants the opening sentence that points to the previous comment.
Rule 170 amendment (24 Dec 2026): --ticket-status "<Jira status read live now>" is REQUIRED for a new comment, and only "Ready for QA" or "Testing QA" pass:
a ticket the developer has not handed over is not retested, not commented with a QA verdict and not moved.
24 Dec 2026: pictures appended with inlineFileId carry NO size, so Jira shows them tiny. After posting ALWAYS edit the comment once with the body from
size_comment_html.py (true width and height, full width); --edit-of-posted refuses a picture without a size.
Usage: python3 build/testing-tools/qa_comment_gate.py <comment.html|.md|.txt> --ticket-status "<live status>" [--inline-files N] [--half-fixed] [--edit-of-posted]   ·   --selftest"""
import re, sys, html, os, tempfile


GREEN = re.compile(r'<strong>\s*<span style="color:\s*#36b37e">\s*\(PASSED\b[^)]*\)\s*</span>\s*</strong>|<span style="color:\s*#36b37e">\s*<strong>\s*\(PASSED\b[^)]*\)\s*</strong>\s*</span>', re.I)  # either order: Jira stores span>strong


def on_stage(status, text):   # 29 Dec 2026, QA lead on SV-15114 in Testing Stage ("I think you either have not tested it or you have not posted the results") and L0424 ("Testing Stage" is re-tested at once): there a comment passes only when it is about Staging
    return (status or '').strip().lower() in ('testing stage', 'testing staging') and 'app.staging.shopview.com' in text
def handed_over(status):
    """True only when the developer has given the ticket to QA (QA lead, 24 Dec 2026)."""
    return re.sub(r'\s+', ' ', (status or '').strip().lower()) in ('ready for qa', 'testing qa')


def judge(raw, inline_files=0, edit_of_posted=False, half_fixed=False):
    text = html.unescape(re.sub(r'<[^>]+>', '\n', raw)); lines = [l.strip() for l in text.splitlines() if l.strip()]
    bad = []
    first = re.sub(r'[*_→\->\s]+', ' ', lines[0]).strip() if lines else ''
    m = re.match(r'^QA Status: (Passed|Failed|Blocked)\b', first)
    if not m: bad.append('first line must be "→ QA Status: Passed", "→ QA Status: Failed" or "→ QA Status: Blocked" (got: %r)' % (lines[0][:80] if lines else ''))
    if not re.search(r'https?://\S+', raw): bad.append('no site link (where it was tested)')
    if not re.search(r'\b\d{1,2} (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* 20\d\d\b|\b20\d\d-\d\d-\d\d\b', text): bad.append('no date')
    pics = len(re.findall(r'data-type="media"', raw)) + len(re.findall(r'![^!\s|]+\.(?:png|jpe?g)(?:\|[^!]*)?!', raw, re.I)) + len(re.findall(r'!\[[^\]]*\]\([^)]+\)', raw))
    if not edit_of_posted and re.search(r'data-type="media"[^>]*data-id="', raw):
        bad.append('hand-built media node in a new comment: it will NOT be attached — upload, then pass the ids as inlineFileId (Rule 154, 17 Dec)')
    pics += inline_files
    if edit_of_posted:
        for m0 in re.finditer(r'<div data-type="media"[^>]*>', raw):
            if not (re.search(r'data-width="\d+"', m0[0]) and re.search(r'data-height="\d+"', m0[0])):
                bad.append('a picture without data-width and data-height: Jira draws it tiny until somebody edits the comment (QA lead, 24 Dec) — build the body with size_comment_html.py'); break
    if pics == 0: bad.append('no inline annotated picture')
    n_passed = len(re.findall(r'\(PASSED\b', text)); n_green = len(GREEN.findall(raw))
    if n_passed != n_green: bad.append(f'{n_passed - n_green} "(PASSED)" not bold green — write <strong><span style="color: #36b37e">(PASSED)</span></strong> (QA lead, 17 Dec)')
    st = m.group(1) if m else None
    other = {'Passed': ('FAILED', 'BLOCKED'), 'Failed': ('PASSED', 'BLOCKED'), 'Blocked': ('PASSED', 'FAILED')}.get(st, ())
    for o in other:
        if re.search(r'\(%s\b' % o, text): bad.append(f'says {st} but lists a ({o}) check — one status per comment (Rule 162): move it to its own comment')
    if st == 'Failed' and not re.search(r'data-type="mention"|\[~[^\]]+\]|(^|\s)@[A-Z][a-z]+', raw): bad.append('a Failed comment must @mention the assigned developer (Rule 170)')
    if st == 'Failed' and half_fixed and not re.search(r'everything that has been fixed is confirmed in the previous comment', text, re.I): bad.append('a half-fixed ticket: the comment must open with "Everything that has been fixed is confirmed in the previous comment (checks …). What still needs a fix is listed below." (Rule 170)')
    if st == 'Blocked':
        if not re.search(r'data-type="mention"|\[~[^\]]+\]|(^|\s)@[A-Z][a-z]+', raw): bad.append('a Blocked comment must @mention the people who can unblock it (Rule 162)')
        if not re.search(r'information needed|what is needed', text, re.I): bad.append('a Blocked comment must carry an "Information needed" list: one complete ask per person (Rule 162)')
    return bad, pics


def selftest():
    pic = '<figure data-type="media-single"><div data-type="media" data-id="x" data-width="10" data-height="10"></div></figure>'
    G = '<strong><span style="color: #36b37e">(PASSED)</span></strong>'
    site = '<p>Retested on https://sv12289.qa.shopview.com, 15 Dec 2026.</p>'
    ment = '<span data-type="mention" data-user-id="1">@Dipesh</span>'
    cases = [
        ('accept Passed', f'<p><strong>→ QA Status: Passed</strong> (checks 1 and 2)</p>{site}<ol><li>a {G}</li></ol>{pic}', True),
        ('refuse plain (PASSED)', f'<p><strong>→ QA Status: Passed</strong></p>{site}<ol><li>a (PASSED)</li></ol>{pic}', False),
        ('accept Blocked', f'<p><strong>→ QA Status: Blocked</strong> (checks 3)</p><p>Checks 1 and 2 have passed QA and are recorded in the comment below.</p>{site}<ol start="3"><li>c (BLOCKED)</li></ol>{pic}<p>Information needed:</p><ul><li>{ment} check 3: ...</li></ul>', True),
        ('refuse mixed Passed+Blocked', f'<p>→ QA Status: Passed</p>{site}<ol><li>a (PASSED)</li><li>b (BLOCKED)</li></ol>{pic}', False),
        ('refuse Blocked with a passed check', f'<p>→ QA Status: Blocked</p>{site}<ol><li>a (PASSED)</li><li>b (BLOCKED)</li></ol>{pic}<p>Information needed:</p>{ment}', False),
        ('refuse Blocked without a mention', f'<p>→ QA Status: Blocked</p>{site}<ol><li>b (BLOCKED)</li></ol>{pic}<p>Information needed: something</p>', False),
        ('refuse Blocked without the asks', f'<p>→ QA Status: Blocked</p>{site}<ol><li>b (BLOCKED)</li></ol>{pic}<p>{ment} please look</p>', False),
        ('refuse Failed without a mention', f'<p>→ QA Status: Failed</p>{site}<ol><li>a (FAILED)</li></ol>{pic}', False),
        ('accept Failed with a mention', f'<p>→ QA Status: Failed</p>{site}<p>{ment}</p><ol><li>a (FAILED)</li></ol>{pic}', True),
        ('refuse no status line', f'<p>Retest done</p>{site}{pic}', False),
        ('refuse no picture', f'<p>→ QA Status: Passed</p>{site}', False),
    ]
    b1, _ = judge(f'<p>→ QA Status: Passed</p>{site}<ol><li>a {G}</li></ol>{pic}'); ok0 = bool(b1)
    print(('PASS ' if ok0 else 'FAIL ') + 'refuse hand-built media node in a new comment')
    b2, _ = judge(f'<p>→ QA Status: Passed</p>{site}<ol><li>a {G}</li></ol>', inline_files=2); ok1 = not b2
    print(('PASS ' if ok1 else 'FAIL ') + 'accept pictures given as --inline-files' + ('' if ok1 else f' — {b2}'))
    ok = True
    for name, body, want in cases:
        bad, _ = judge(body, edit_of_posted=True); got = not bad
        print(('PASS ' if got == want else 'FAIL ') + name + ('' if got == want else f'  — {bad}')); ok &= got == want
    b3, _ = judge(f'<p>→ QA Status: Passed</p>{site}<ol><li>a {G}</li></ol>' + pic.replace(' data-width="10" data-height="10"', ''), edit_of_posted=True); ok3 = bool(b3)
    print(('PASS ' if ok3 else 'FAIL ') + 'refuse a posted picture without its size')
    ok2 = ok3 and all(handed_over(x) for x in ('Ready for QA', 'TESTING QA')) and not any(handed_over(x) for x in ('Open', 'Ready to Fix', 'In Progress', 'Code Review', 'Rejected from Testing', 'QA Complete', '', None))
    ok2 = ok2 and on_stage('TESTING STAGE', 'https://app.staging.shopview.com') and not on_stage('TESTING STAGE', 'https://sv1.qa.shopview.com') and not on_stage('In Progress', 'https://app.staging.shopview.com')
    print(('PASS ' if ok2 else 'FAIL ') + 'only Ready for QA / Testing QA count as handed over to QA; Testing Stage only for a Staging result')
    return 0 if (ok and ok0 and ok1 and ok2) else 1


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--selftest': sys.exit(selftest())
    a = sys.argv[1:]; raw = open(a[0], encoding='utf-8').read()
    nf = int(a[a.index('--inline-files') + 1]) if '--inline-files' in a else 0
    bad, pics = judge(raw, nf, '--edit-of-posted' in a, '--half-fixed' in a)
    if '--edit-of-posted' not in a:
        ts = a[a.index('--ticket-status') + 1] if '--ticket-status' in a else None
        if ts is None: bad.append('give --ticket-status "<the ticket\'s Jira status, read live now>" (Rule 170, 24 Dec)')
        elif not handed_over(ts) and not on_stage(ts, open(a[0], errors='replace').read()): bad.append(f'the ticket is "{ts}": the developer has not handed it to QA. Do not retest, comment a verdict or move it; wait for Ready for QA / Testing QA (Rule 170, 24 Dec)')
    if bad: print('REFUSED (Rules 154/162):\n- ' + '\n- '.join(bad)); sys.exit(1)
    print(f'OK (Rules 154/162): status line, link, date, {pics} picture(s)')
