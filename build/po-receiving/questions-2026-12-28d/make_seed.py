"""PO and Receiving question 156 (28 Dec 2026). QA lead: "Yes, add that question to Ammar's page". Question only, never an answer (Rule 163)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))
q=dict(n=156,area='PO and Receiving',story='Find POs and trace purchasing history',title='Open jobs that already have several POs on release day',
 stem='Can a work order that is still open on release day already have several POs? If not, can we skip the tests for it?',
 where='In the app: Parts › Purchase Orders, and the work order itself; PRD v146 S15-R22',
 context='The PRD (S15-R22) says that a work order open at release that already has several POs keeps them, and that later purchases go on its most recently created PO. Your answer to question 44 on the page "Fast POs PRD Review" says the same for New PO. Today\'s app keeps one PO per work order: when a second part is ordered, it goes on the same PO, even after everything on that PO was received. We tried more than 40 times on staging and could not make a work order with two POs. Staging does have 18 older work orders with several POs, but all of them are paid. So nobody can set up these three tests: a part ordered on the work order, a second vendor\'s part, and a part added with New PO.',
 options=[dict(k='a',t='No open work order will have several POs on release day. Skip these tests.',rec=True,why='Today\'s app no longer makes them, and every one we found on staging is already paid.'),
  dict(k='b',t='Yes, it can happen. Keep the tests, and engineering prepares such a work order on staging before the release.',rec=False,why='')],
 waiting=2,pictures=[],held_cases=['PR-S15-S17','PR-S15-S18'])
json.dump(q,open(H+'/seed/q156.json','w'),ensure_ascii=False,indent=1); print(json.dumps(q,ensure_ascii=False))
