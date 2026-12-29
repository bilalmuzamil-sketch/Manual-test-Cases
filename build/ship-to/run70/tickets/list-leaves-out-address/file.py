"""file.py — files the Story Defect "address left out of the Ship To list" through the QA lead's own Jira key (his yes, 29 Dec 2026): issue, picture in the description, link to the story, read back. Usage: python3 file.py [--go]"""
import json, sys, os
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools'); import jira_comment_as_him as J
B = lambda s: {'type': 'text', 'text': s, 'marks': [{'type': 'strong'}]}; I = lambda s: {'type': 'text', 'text': s, 'marks': [{'type': 'em'}]}; C = lambda s: {'type': 'text', 'text': s, 'marks': [{'type': 'code'}]}; A = lambda s, u: {'type': 'text', 'text': s, 'marks': [{'type': 'link', 'attrs': {'href': u}}]}
T = lambda x: {'type': 'text', 'text': x} if isinstance(x, str) else x; P = lambda *x: {'type': 'paragraph', 'content': [T(y) for y in x]}; H = lambda s: {'type': 'heading', 'attrs': {'level': 2}, 'content': [T(s)]}
LI = lambda *x: {'type': 'listItem', 'content': list(x)}; UL = lambda *x: {'type': 'bulletList', 'content': list(x)}; OL = lambda *x: {'type': 'orderedList', 'attrs': {'order': 1}, 'content': list(x)}
TITLE = 'Ship To – Address List on a Work Order Can Leave Out a Saved Address until It Is Opened Again'
def doc(fig=None): return {'type': 'doc', 'version': 1, 'content': [
 H('Description'), P(B('What the PRD requires:'), ' the Ship To list shows ', B('all the saved addresses'), ' of the customer, A to Z.'),
 P(B('What happens instead:'), ' now and then the list on a work order opens ', B('without one of the saved addresses'), '. No message shows, and the address stays missing for as long as the list is open.'),
 P('For example:'), UL(LI(P('A customer has two saved addresses, ', I('Lake Yard'), ' and ', I('River Yard'), '. The work order ships to ', I('Lake Yard'), '.')), LI(P('The list opens with ', I('Lake Yard'), ' only. ', I('River Yard'), ' cannot be picked.')), LI(P('Closing the list and opening it again shows both.'))),
 P('It is rare: it needs a computer that is very busy at the moment the list opens. On a computer that is not overloaded the list was complete every time (56 of 56).'),
 H('Steps to Reproduce'), OL(
  LI(P('Create a customer with two saved Ship To addresses, ', I('Lake Yard'), ' and ', I('River Yard'), '.')),
  LI(P('Create a work order for this customer with ', I('Lake Yard'), ' in ', B('Ship To'), ', and open it.')),
  LI(P('Make the browser as slow as on a very busy computer: press ', C('F12'), ', click ', B('Console'), ', paste this line and press Enter. (Without it the fault shows only by chance.)'), P(C('const r = requestAnimationFrame.bind(window); window.requestAnimationFrame = f => setTimeout(() => r(f), 600);'))),
  LI(P('Click the ', B('Ship To'), ' field on the Customer card and wait a few seconds.'), UL(LI(P(I('Lake Yard'), ' is listed, ', I('River Yard'), ' is not.')))),
  LI(P('Press ', B('Escape'), ' and click the ', B('Ship To'), ' field again.'), UL(LI(P('Both addresses are listed.'))))),
 P(B('Actual Result:'), ' a saved address is missing from the list, without any message.'), P(B('Expected Result:'), ' every saved address is in the list the first time it opens.'),
 H('Screenshots')] + ([fig] if fig else []) + [
 H('Environment'), P('Staging: ', A('https://app.staging.shopview.com', 'https://app.staging.shopview.com'), ' (build v26.52.5-c960de8), location Staging Heavy Duty - 9919, work order S2-81887, seen 29 Dec 2026.'), P('It happened by itself in test runs on Staging on 26, 28 and 29 Dec 2026. Ship To is not on production yet.'),
 H('Why it was not reported on the QA branch'), P('It did not show there. It appears only on a very busy computer; on Staging many tests ran at the same time.'),
 H('Sources'), UL(LI(P(B('Ship To PRD, v43, S6-R1'), ' (', A('Confluence page 1044676610', 'https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1044676610/Ship+To'), ', read 29 Dec 2026): ', I('"The list shows the customer\'s name with "This customer" under it, the document\'s one-off address when it has one (S5-R6), then the saved addresses A to Z by name, then any new address still held until the customer or asset window is saved, then a divider and "Add Address" last."')))),
 H('Test case'), P(A('https://tms.shopview.com/cases/10005635', 'https://tms.shopview.com/cases/10005635'))]}
if __name__ == '__main__':
    if '--go' not in sys.argv: print(TITLE); print(json.dumps(doc())[:200]); sys.exit()
    if os.path.exists('filed.json'): sys.exit('already filed: ' + open('filed.json').read())
    s, j = J.call('POST', '/issue', {'fields': {'project': {'key': 'SV'}, 'issuetype': {'name': 'Story Defect'}, 'parent': {'key': 'SV-13632'}, 'priority': {'name': 'Medium'}, 'summary': TITLE, 'description': doc()}}); assert s == 201, (s, j); k = j['key']; json.dump({'key': k}, open('filed.json', 'w')); print(k)
    mid = J.attach(k, 'address-left-out.png'); print('edit', J.call('PUT', f'/issue/{k}', {'fields': {'description': doc(J.figure(mid, 'address-left-out.png'))}})); print('link', J.call('POST', '/issueLink', {'type': {'name': 'Relates'}, 'inwardIssue': {'key': k}, 'outwardIssue': {'key': 'SV-13632'}}))
    s, j = J.call('GET', f'/issue/{k}?expand=renderedFields'); f = j['fields']; print(f['summary'], f['issuetype']['name'], f['parent']['key'], f['priority']['name'], f['status']['name'], [(l['type']['name'], (l.get('inwardIssue') or l.get('outwardIssue'))['key']) for l in f['issuelinks']], [a['filename'] for a in f['attachment']], j['renderedFields']['description'].count('<img'))
