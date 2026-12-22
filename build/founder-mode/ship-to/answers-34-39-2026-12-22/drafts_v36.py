# PRD v36 (22 Dec 2026, 15:43 UTC, dev questions): S10-R9 and S10-N5. No earlier case covers either; no earlier case contradicts them.
S10SEC = "Ship To / Editing or deleting a saved address that documents use"
R9 = PRD + ' S10-R9: "The list shows documents the user can\'t edit first. With more than 10 documents, it shows the first 10, then a blue "Show all" link that lists every document; the list scrolls inside the window and the buttons stay in view."'
N5 = PRD + ' S10-N5: ""Update All" changes at most 500 documents in one save. When more than 500 Open documents use the address, the save is refused, nothing changes, and the window shows "Update All can change up to 500 documents at once. Choose Just The Saved Address.""'
M500 = '"Update All can change up to 500 documents at once. Choose Just The Saved Address."'
def yard(n, st, zp): return f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" at {st}, Kelowna, British Columbia {zp}, Canada.'
def edit(n, new): return [f'Open the customer page of "{n} Shop".', 'Click "Edit Customer".', 'Click the "Ship To" field.', f'Click the edit icon of "{n} Yard".', f'Change Address 1 to "{new}".', 'Click "Save" in the Edit Address window.']
def edres(new): return ["The customer page opens.", "The Edit Customer window opens.", "The Ship To list opens.", "The Edit Address window opens.", f'Address 1 reads "{new}".']
CU = SIGN + "'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'"

new("V36-1", title="The update question lists the documents you can't edit first", refs="SV-13636 (S10-R9 S10-N1)", section=S10SEC,
    pre_l=[CU + ", with access to the test location only.", "Have a second location in the organization that this user cannot access; below it is called the other location.", yard("ST-V36-1", "3601 Richter Street", "V1Y 3T6"),
           'Have three Estimate work orders for "ST-V36-1 Shop" created for this test, each with Ship To "ST-V36-1 Yard", in this order: ST-V36-1-1 and ST-V36-1-2 at the test location, then ST-V36-1-3 at the other location (created by a user who can reach it).'],
    steps_l=edit("ST-V36-1", "3611 Richter Street"),
    results=edres("3611 Richter Street") + [['The question reads "3 open estimates use ST-V36-1 Yard. Update them too?"', 'Work order ST-V36-1-3 is the first in the list, with "(you can\'t edit it, so it keeps the old address)".', "ST-V36-1-1 and ST-V36-1-2 follow it, without that note."]],
    why="New rule in PRD version 36, changed today at 15:43 UTC.", driving_line=R9)

new("V36-2", title="More than 10 documents show the first 10 and a blue Show all link", refs="SV-13636 (S10-R9)", section=S10SEC,
    pre_l=[CU + ".", yard("ST-V36-2", "3602 Richter Street", "V1Y 3T7"), 'Have 25 Estimate work orders for "ST-V36-2 Shop" created for this test, each with Ship To "ST-V36-2 Yard"; note their numbers.'],
    steps_l=edit("ST-V36-2", "3612 Richter Street") + ['Click "Show all".', "Scroll to the end of the list."],
    results=edres("3612 Richter Street") + [['The question reads "25 open estimates use ST-V36-2 Yard. Update them too?"', 'Ten of the work orders are listed, then a blue "Show all" link.'],
             ["The list now holds all 25 work orders.", "The list scrolls inside the window."], ["All 25 numbers you noted are in the list, once each.", '"Just The Saved Address" and "Update All" stay in view the whole time.']],
    why="New rule in PRD version 36, changed today at 15:43 UTC.", driving_line=R9)

new("V36-3", title="Exactly 10 documents are all listed, with no Show all link", refs="SV-13636 (S10-R9)", section=S10SEC,
    pre_l=[CU + ".", yard("ST-V36-3", "3603 Richter Street", "V1Y 3T8"), 'Have ten Estimate work orders for "ST-V36-3 Shop" created for this test, each with Ship To "ST-V36-3 Yard"; note their numbers.'],
    steps_l=edit("ST-V36-3", "3613 Richter Street"),
    results=edres("3613 Richter Street") + [['The question reads "10 open estimates use ST-V36-3 Yard. Update them too?"', "All ten numbers are listed.", 'There is no "Show all" link.']],
    why='The edge of the new rule: "more than 10" starts at 11.', driving_line=R9)

BULK = 'The work orders are made in bulk with the script named in this feature\'s setup notes, not by hand.'
def card(n, new): return [f"Open work order {n}-1.", "Expand the Customer card.", 'Click the "Ship To" field.', f'Click the edit icon of "{n} Yard".', f'Change Address 1 to "{new}".', 'Click "Save" in the Edit Address window.', 'Click "Update All".']
def cres(n, new, c): return [f"Work order {n}-1 opens.", f'The "Ship To" field reads "{n} Yard".', "The Ship To list opens.", "The Edit Address window opens.", f'Address 1 reads "{new}".', f'The question reads "{c} open estimates use {n} Yard. Update them too?"']
new("V36-4", title="Update All is refused when more than 500 documents use the address", refs="SV-13636 (S10-N5 S10-R3)", section=S10SEC,
    pre_l=[CU + ".", yard("ST-V36-4", "3604 Richter Street", "V1Y 3T9"), 'Have 501 Estimate work orders for "ST-V36-4 Shop" created for this test, each with Ship To "ST-V36-4 Yard"; the first is work order ST-V36-4-1 and the last is work order ST-V36-4-501. ' + BULK],
    steps_l=card("ST-V36-4", "3614 Richter Street") + ["In a second tab, open work order ST-V36-4-501.", "Expand its Customer card.", 'Back in the first tab, click "Just The Saved Address".', "Reload work order ST-V36-4-1.", "Expand its Customer card.", 'Click the "Ship To" field.'],
    results=cres("ST-V36-4", "3614 Richter Street", 501) + [[f"The window stays open and shows {M500}", "Nothing is saved."], "Work order ST-V36-4-501 opens.", 'The Ship To hint line reads "3604 Richter Street, Kelowna", the old address.',
             "The Edit Address window closes.", "Work order ST-V36-4-1 opens.", 'The hint line still reads "3604 Richter Street, Kelowna": the document keeps its copy.', 'The list shows "ST-V36-4 Yard" with "3614 Richter Street": only the saved address changed.'],
    why="New limit in PRD version 36, changed today at 15:43 UTC. It needs 501 work orders, so I would make them with a script for the tester.", driving_line=N5)
new("V36-5", title="Update All still works with exactly 500 documents", refs="SV-13636 (S10-N5 S10-R4)", section=S10SEC,
    pre_l=[CU + ".", yard("ST-V36-5", "3605 Richter Street", "V1Y 3V1"), 'Have 500 Estimate work orders for "ST-V36-5 Shop" created for this test, each with Ship To "ST-V36-5 Yard"; the first is work order ST-V36-5-1 and the last is work order ST-V36-5-500. ' + BULK],
    steps_l=card("ST-V36-5", "3615 Richter Street") + ["Open work order ST-V36-5-1.", "Expand its Customer card.", "Open work order ST-V36-5-500.", "Expand its Customer card."],
    results=cres("ST-V36-5", "3615 Richter Street", 500) + ["The window closes once everything is saved, with no error.", "Work order ST-V36-5-1 opens.", 'The hint line reads "3615 Richter Street, Kelowna".', "Work order ST-V36-5-500 opens.", 'The hint line reads "3615 Richter Street, Kelowna".'],
    why="The edge of the new limit: 500 is still allowed.", driving_line=N5)
