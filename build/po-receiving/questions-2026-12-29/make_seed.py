"""PO and Receiving questions 157 and 158 (29 Dec 2026). QA lead: "Yes, add the nine questions to Ammar's page". Seven of the nine were already
settled (see WHY-NOT-ASKED.md). Questions only, never an answer (Rule 163)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))
Q=[dict(n=157,area='PO and Receiving',story='Expose truthful vendor invoice line destinations',title='The other location marks its invoice "Not A Separate Vendor Invoice"',
 stem='Does a duplicate-number hold also clear by itself when the other location uses "Not A Separate Vendor Invoice" on its own invoice?',
 where='In the app: Parts › Vendor Invoices, the held vendor invoice; PRD v146 S13-R19, item 117 of your comment of 28 December',
 context='Example: Calgary and Edmonton both have Napa invoice 123, and both are held for the same number. Calgary chooses "Not A Separate Vendor Invoice" on its own, so it reads "Cancelled: Not A Separate Vendor Invoice". Your answer to question 131 on the page "Fast POs PRD Review" says Edmonton\'s hold clears when Calgary deletes its invoice, or corrects its number or vendor. It doesn\'t name this third way. The cancelled invoice stays in the list with number 123.',
 options=[dict(k='a',t='Yes. A cancelled invoice no longer uses the number, so Edmonton\'s hold clears and its history records "Duplicate invoice number hold cleared. No other location uses this number now."',rec=True,why='Nothing is owed on the cancelled invoice, so no real duplicate is left. It also works the same way as deleting it.'),
  dict(k='b',t='No. The hold stays until someone at Edmonton clears it with one of the buttons on the invoice.',rec=False,why='')],
 waiting=0,pictures=[],held_cases=[]),
 dict(n=158,area='PO and Receiving',story='Price parts at receipt and complete missing costs',title='One stock part received once with a cost and once without',
 stem='What do Inventory Value and Parts Velocity show for a stock part when some of its units have a cost and others don\'t have one yet?',
 where='In the app: Reports › Inventory Value and Reports › Parts Velocity; PRD v146 S9-R14, S9-R32',
 context='Example: 2 pumps are received at $100.00 each, and later 2 more with no cost. All 4 are in stock. Units without a cost go into Avg Cost at $0.00 (S9-R32), so the Avg Cost becomes $50.00 and the stock is worth $200.00. Your answer to question 155 on this page covers a row that adds up several parts. This row is one part with some costs known and some missing.',
 options=[dict(k='a',t='Total Cost shows $200.00 with "Cost Pending" beside it. Unit Cost, Avg Cost, Margin and Margin % show only "Cost Pending".',rec=True,why='The $200.00 is really known. The $50.00 is not: it counts the missing cost as $0.00, which S9-R14 says a report must not show as final.'),
  dict(k='b',t='Every one of these columns shows its number with "Cost Pending" beside it, for example Unit Cost $50.00 and Total Cost $200.00.',rec=False,why=''),
  dict(k='c',t='Every one of these columns shows only "Cost Pending" until all units have a cost.',rec=False,why='')],
 waiting=0,pictures=[],held_cases=[])]
for q in Q: json.dump(q,open(f'{H}/seed/q{q["n"]}.json','w'),ensure_ascii=False,indent=1)
