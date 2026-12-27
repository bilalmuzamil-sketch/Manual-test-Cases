#!/usr/bin/env python3
"""file_defect.py — 27 Dec 2026: files the Story Defect "ticking only one labor rate in a long list" under SV-13758 through the QA lead's own Jira key (his words: "yes to all, write the new words and file both defects"), pictures inline, links to SV-13758 and SV-9478, read back. --go writes; without it only the gate runs. A second run refuses when the same title exists."""
import json, os, subprocess, sys, urllib.parse
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(H + '/../../../testing-tools'); sys.path.insert(0, R); import jira_comment_as_him as J
TITLE = json.load(open(H + '/GENUINE.json'))['title']; S = {'type': 'strong'}; E = {'type': 'em'}; B = 'https://shopview.atlassian.net/browse/'
def T(s, *m): return {'type': 'text', 'text': s, **({'marks': list(m)} if m else {})}
def L(s, u): return T(s, {'type': 'link', 'attrs': {'href': u}})
def P(*c): return {'type': 'paragraph', 'content': [T(x) if isinstance(x, str) else x for x in c]}
def HD(s): return {'type': 'heading', 'attrs': {'level': 2}, 'content': [T(s)]}
def LI(*b): return {'type': 'listItem', 'content': list(b)}
def UL(*i): return {'type': 'bulletList', 'content': [LI(P(*x)) for x in i]}
CHRIS = {'type': 'mention', 'attrs': {'id': '712020:aa00b8d6-a71f-4259-8919-82a304227c20', 'text': '@Chris Ward'}}; PRD = 'https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1042710552'
def doc(m1=None, m2=None):
    return {'type': 'doc', 'version': 1, 'content': [
      P(CHRIS, ' we found this while testing Technician Production on the QA site.'),
      HD('Description'),
      P(T('What the PRD requires:', S), ' the Labor Rate filter keeps or drops whole lines by their labor rate, and each labor rate can be looked at alone.'),
      P(T('What happens instead:', S), ' in a shop with a long list of labor rates, ticking ', T('only one', S), ' rate makes the report fail to load.'),
      P('For example:'),
      UL(['with 141 labor rates in the shop, the report fails with any single rate ticked;'], ['it fails from about 135 unticked labor rates and technicians together;'], ['from about 110 unticked, reloading the page, or opening its link in another tab, shows an error page;'], ['with one rate unticked, or with 100 unticked, the report loads.']),
      P('The page address lists every labor rate and technician that is not ticked, and it gets too long. ', L('SV-9478', B + 'SV-9478'), ' fixed the same fault on the other reports.'),
      HD('Steps to Reproduce'),
      {'type': 'orderedList', 'attrs': {'order': 1}, 'content': [
        LI(P('Sign in as Admin at a shop with a long list of labor rates (the shop on the QA site below has 141).')),
        LI(P('Click ', T('Reports', S), ', then ', T('Technician Production', S), '.')),
        LI(P('Click the ', T('Labor Rate', S), ' chip.'), UL(['Every labor rate is ticked.'])),
        LI(P('Click ', T('Select all', S), ' to untick every labor rate.')),
        LI(P('Search for ', T('General Labor', S), ' and tick it.'), UL(['"Something went wrong loading this report. Please try again." shows.'])),
        LI(P('Click ', T('Retry', S), '.'), UL(['The same message shows again.']))]},
      P('On the QA site a red message "QA env is sleeping" follows, and the browser goes to the "Environment Sleeping" page. The site is not asleep: the failed request is taken for a sleeping site.'),
      P(T('Actual Result:', S), ' the report does not load when only one labor rate of a long list is ticked.'),
      P(T('Expected Result:', S), ' the report shows the lines of the ticked labor rate, however long the list is. Its link and a reload open the same view.'),
      HD('Screenshots'), P(T('1. Only "General Labor" is ticked, and the report does not load', S))] + ([m1] if m1 else []) + [P(T('2. The link of a view with 120 labor rates unticked', S))] + ([m2] if m2 else []) + [
      HD('Environment'),
      P('QA site: ', L('https://sv13755.qa.shopview.com/reports/technician-production', 'https://sv13755.qa.shopview.com/reports/technician-production'), ' (build v26.52.3-5a5b6fa), Admin, location TP Location-A, seen 27 Dec 2026.'),
      P('Technician Production is not on Production yet.'),
      HD('Sources'),
      UL([T('Technician Production Report PRD, version 40', S), ' (', L('Confluence page 1042710552', PRD), ', read 27 Dec 2026), S5-R15: ', T('"The Labor Rate filter keeps or drops whole lines by the line\'s labor rate: hours, labor and parts go with the line."', E)],
         ['S5-R17: ', T('"Each labor rate alone adds back to the all-rates report, to the cent, except lines covered by S5-E5."', E)],
         ['S5-R21: ', T('"Every filter value is part of the page link, so a shared link opens the same view, except as S5-N2, S5-N6 and S5-E2 say."', E)]),
      HD('Test case')] + [P(L(f'https://tms.shopview.com/cases/{i}', f'https://tms.shopview.com/cases/{i}')) for i in (10006293, 10006298)]}
if __name__ == '__main__':
    g = subprocess.run([sys.executable, R + '/genuine_gate.py', '--check', H], capture_output=True, text=True); print(g.stdout.strip()); assert g.returncode == 0
    if '--go' not in sys.argv: print(TITLE); sys.exit()
    q = urllib.parse.quote('project = SV AND parent = SV-13758'); s, r = J.call('GET', f'/search/jql?jql={q}&fields=summary'); assert s == 200 and not [i for i in r['issues'] if i['fields']['summary'] == TITLE], (s, r); print('already under the story:', [(i['key'], i['fields']['summary'][:80]) for i in r['issues']])
    me = J.call('GET', '/myself')[1]['accountId']
    s, r = J.call('POST', '/issue', {'fields': {'project': {'key': 'SV'}, 'issuetype': {'name': 'Story Defect'}, 'parent': {'key': 'SV-13758'}, 'summary': TITLE, 'priority': {'name': 'Medium'}, 'customfield_10385': [{'accountId': me}], 'description': doc()}}); print(s, r if s != 201 else r['key']); assert s == 201; K = r['key']
    m = [J.figure(J.attach(K, H + '/' + f), H + '/' + f) for f in ('1-report-does-not-load.png', '2-link-does-not-open.png')]; s, r = J.call('PUT', f'/issue/{K}', {'fields': {'description': doc(*m)}}); print('pictures in text', s, r)
    for o in ('SV-13758', 'SV-9478'): print('link', o, J.call('POST', '/issueLink', {'type': {'name': 'Relates'}, 'inwardIssue': {'key': K}, 'outwardIssue': {'key': o}})[0])
    s, r = J.call('GET', f'/issue/{K}?expand=renderedFields&fields=summary,status,issuetype,priority,parent,customfield_10385,description,attachment,issuelinks'); f = r['fields']; print(K, f['summary'], '|', f['status']['name'], f['issuetype']['name'], f['priority']['name'], f['parent']['key'], [a['displayName'] for a in f['customfield_10385'] or []], '| pictures', r['renderedFields']['description'].count('<img'), 'attachments', len(f['attachment']), 'links', len(f['issuelinks']))
