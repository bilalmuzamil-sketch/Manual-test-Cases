#!/usr/bin/env python3
"""file_bug.py — 26 Dec 2026: files the regular Bug "Edit Customer deletes the website" through the QA lead's own Jira key (his order: file what is verified to be real), pictures inline, read back. --go writes; without it the text is printed. A second run refuses when a ticket with the same title exists."""
import json, os, subprocess, sys, urllib.parse
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(H + '/../../../../testing-tools'); sys.path.insert(0, R); import jira_comment_as_him as J
TITLE = json.load(open(H + '/GENUINE.json'))['title']; S = {'type': 'strong'}; C = {'type': 'code'}; E = {'type': 'em'}
def T(s, *m): return {'type': 'text', 'text': s, **({'marks': list(m)} if m else {})}
def L(s, u): return T(s, {'type': 'link', 'attrs': {'href': u}})
def P(*c): return {'type': 'paragraph', 'content': [T(x) if isinstance(x, str) else x for x in c]}
def HD(s): return {'type': 'heading', 'attrs': {'level': 2}, 'content': [T(s)]}
def LI(*b): return {'type': 'listItem', 'content': list(b)}
def UL(*i): return {'type': 'bulletList', 'content': [LI(P(*x)) for x in i]}
CHRIS = {'type': 'mention', 'attrs': {'id': '712020:aa00b8d6-a71f-4259-8919-82a304227c20', 'text': '@Chris Ward'}}
def doc(m1=None, m2=None):
    return {'type': 'doc', 'version': 1, 'content': [
      P(CHRIS, ' we found this while testing Ship To. It is not caused by Ship To: it happens on Production, which does not have Ship To yet.'),
      HD('Description'),
      P(T('What the requirement says:', S), ' when an address is picked from the suggestions, it fills in the remaining ', T('address', S), ' fields.'),
      P(T('What happens instead:', S), ' picking an address also ', T("empties the customer's Website field", S), '. Save then deletes the stored website, and no message says so.'),
      P('For example:'),
      UL(['the phone number and the notes stay as they were; only the website is emptied;'], ['when the same address is typed by hand, without picking a suggestion, the website stays;'], [T('Edit Vendor', S), ' empties the vendor\'s Website field in the same way.']),
      HD('Steps to Reproduce'),
      {'type': 'orderedList', 'attrs': {'order': 1}, 'content': [
        LI(P('Click ', T('Customers', S), ' and ', T('New Customer', S), '. Type a name and a ', T('Website', S), ' (for example ', T('example.com', C), '), and save.')),
        LI(P("On the customer's page, look at ", T('Website', S), ' on the left.'), UL(['It shows the website.'])),
        LI(P('Click the ', T('Edit Customer', S), ' icon beside the name.')),
        LI(P('In ', T('Address 1', S), ', type an address in the country of your shop (for example ', T('3799 South Las Vegas Boulevard', C), ' for a shop in the United States) and click the first suggestion.')),
        LI(P('Scroll down to ', T('Website', S), '.'), UL(['The field is empty.'])),
        LI(P('Click ', T('Save', S), ' and look at ', T('Website', S), " on the customer's page."), UL(['It shows N/A. The website is gone.']))]},
      P(T('Actual Result:', S), ' picking an address suggestion deletes the website that was saved on the customer.'),
      P(T('Expected Result:', S), ' picking an address suggestion fills only the address fields. The website stays as it was.'),
      HD('Screenshots'), P(T('1. The website disappears from the window when the suggestion is picked', S))] + ([m1] if m1 else []) + [P(T("2. After Save it is gone from the customer's page", S))] + ([m2] if m2 else []) + [
      HD('Environment'),
      P('Production: ', L('https://app.shopview.com', 'https://app.shopview.com'), ' (build v26.52.3-937bb3e), a shop in the United States, seen 26 Dec 2026 with two new customers and one vendor.'),
      P('Staging: ', L('https://app.staging.shopview.com', 'https://app.staging.shopview.com'), ' (build v26.52.3-6122ad8), the same on 26 Dec 2026.'),
      HD('Sources'),
      UL([L('SV-1467', 'https://shopview.atlassian.net/browse/SV-1467'), ' Refine Add Customer Modal, Acceptance Criteria, "When searching for an address" (read 26 Dec 2026): ', T('"If/When an address is selected from the auto-complete, then it will fill out the remaining address fields automatically for the user."', E), ' For Edit Customer it asks for the ', T('"Same behaviour on name/address auto-complete".', E)])]}
if __name__ == '__main__':
    g = subprocess.run([sys.executable, R + '/genuine_gate.py', '--check', H], capture_output=True, text=True); print(g.stdout.strip()); assert g.returncode == 0
    if '--go' not in sys.argv: print(TITLE); print(json.dumps(doc())[:300]); sys.exit()
    q = urllib.parse.quote('project = SV AND summary ~ "\\"Edit Customer Deletes\\""'); s, r = J.call('GET', f'/search/jql?jql={q}&fields=summary'); assert s == 200 and not [i for i in r['issues'] if i['fields']['summary'] == TITLE], (s, r)
    me = J.call('GET', '/myself')[1]['accountId']
    s, r = J.call('POST', '/issue', {'fields': {'project': {'key': 'SV'}, 'issuetype': {'name': 'Bug'}, 'summary': TITLE, 'priority': {'name': 'Medium'}, 'customfield_10153': {'value': 'Customers'}, 'customfield_10385': [{'accountId': me}], 'description': doc()}}); print(s, r if s != 201 else r['key']); assert s == 201; K = r['key']
    m = [J.figure(J.attach(K, H + '/' + f), H + '/' + f) for f in ('1-window.png', '2-page.png')]; s, r = J.call('PUT', f'/issue/{K}', {'fields': {'description': doc(*m)}}); print('pictures in text', s, r)
    s, r = J.call('GET', f'/issue/{K}?expand=renderedFields&fields=summary,status,issuetype,priority,customfield_10153,customfield_10385,description,reporter,attachment'); f = r['fields']; print(K, f['summary'], '|', f['status']['name'], f['issuetype']['name'], f['priority']['name'], f['customfield_10153']['value'], [a['displayName'] for a in f['customfield_10385'] or []], '| pictures', r['renderedFields']['description'].count('<img'), 'attachments', len(f['attachment']))
