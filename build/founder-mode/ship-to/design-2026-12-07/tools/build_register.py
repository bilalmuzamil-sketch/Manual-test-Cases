import json, os, re
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = {
 'project': 'Ship To (Founder Mode), epic SV-13430',
 'design': 'https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL, canvas "Ship To" (Nenad Vasic), version 1796614122-dde8, read 7 Dec 2026',
 'prd': 'Confluence 1044676610 "Ship To" v21 (2026-12-04T12:56Z, Chris Ward), saved build/founder-mode/ship-to/sources/CONFLUENCE-1044676610-v21-read-2026-12-07.md',
 'made': '7 Dec 2026, worker B design drive, build/founder-mode/ship-to/design-2026-12-07/',
 'how': 'Rule 130 both directions: text inventory (design -> cases, DESIGN-TEXT-INVENTORY.json, 0 unclassified); spec_to_design_check.py (PRD -> design); every window, list, message and toast listed by hand with rows and buttons in DESIGN-VISUAL-INVENTORY.md section B.',
 'unsent_questions': 2,
 'unsent_note': 'Questions Q-B1 and Q-B2 are drafted in ../PO-QUESTIONS-DRAFT-B.md and NOT sent (worker B does not write to any external system; the coordinator merges them with worker A\'s questions on the suite\'s claude.ai question page and sends). Rule 126.6: unsent must reach 0 before the suite is called complete.',
 'differences': [
  {'id': 'ST-B-D01', 'kind': 'look', 'board': 'doc-modern-invoice, doc-legacy-invoice, doc-modern-estimate, doc-legacy-estimate, doc-modern-partsale (page 8 Printed documents); tax-manual figure 1 (Finance tab estimate)',
   'picture': 'shots/st-p08-doc-modern-invoice-2-after.png, st-p08-doc-legacy-invoice-2-after.png, st-p08-doc-modern-estimate-2-after.png, st-p08-doc-legacy-estimate-2-after.png, st-p08-doc-modern-partsale-2-after.png, st-p05-tax-manual-1-new.png',
   'design_words': 'Ship To block city line printed as "Kelowna, British Columbia V1X" / "7K5" (and "Vancouver, British Columbia V6B" / "1A1", "Kelowna, British Columbia V1Y" / "4N7"): the postal code is split across two lines. Where there is room (credit memos, batch invoice, legacy part sale) it stays whole.',
   'prd_words': 'S11-R2: "The Ship To block is headed "Ship To" and prints its name, street, Address 2 when filled, "City, State/Province ZIP/Postal" and the phone when filled, one per line."',
   'prd_code': 'S11-R2', 'outcome': 'QUESTION', 'question': 'PO-QUESTIONS-DRAFT-B.md Q-B1 (drafted 7 Dec 2026, not sent)', 'held_case': 'ST-D-76',
   'prd_case': 'ST-D-58, ST-D-60, ST-D-61, ST-D-66 (expect "Province Postal" kept together on one line)',
   'note': 'Fact only, not a ruling for Ship To (Rule 126.7): for Bill To the PO answered that the province or state and the postal or ZIP code always stay together on one line in every address block (Bill To sheet Q25, PRD v22 S8-R3a, 2 Dec 2026).'},
  {'id': 'ST-B-D02', 'kind': 'look', 'board': 'customer-page figure 2, dark-window figure 2, customer-change figure 3 (page 2)',
   'picture': 'shots/st-p02-customer-page-2-after.png, st-p11-dark-window-2-dark.png',
   'design_words': 'Customer card: "Ship To" then "Penticton job site · 2150 Dartmouth" / "Drive · Penticton, British Columbia" / "V2A 7W6  Change" (three lines in the left card).',
   'prd_words': 'S2-R1: "When the customer has a default Ship To, the customer page left card shows "Ship To" with the address on one line: name · street [Address 2] · city, State/Province ZIP/Postal (Address 2 only when filled)."',
   'prd_code': 'S2-R1', 'outcome': 'QUESTION', 'question': 'PO-QUESTIONS-DRAFT-B.md Q-B2 (drafted 7 Dec 2026, not sent)', 'held_case': 'ST-D-77',
   'prd_case': 'ST-D-01 (checks format and order, not the line count)'}],
 'settled': [
  {'id': 'ST-B-S01', 'design_words': 'Customer page "Ship To" window footer "Cancel" and "Save"', 'prd_code': 'S2-R4, S2-R7', 'outcome': 'SETTLED', 'ruling': 'S2-R4 names "Save"; S2-R7 names "Cancel" as a way to close the window. Both buttons agree with the PRD.'},
  {'id': 'ST-B-S02', 'design_words': 'Success toasts "Tax changed to GST (5%)." and the invoiced red toast carry a "Close" at the right', 'prd_code': 'S9-R4, S5-N3, section 8', 'outcome': 'SETTLED', 'ruling': 'Section 8: "Toasts fade on their own." The PRD says nothing against a Close; the design is the look source where the PRD is silent (Rule 126.5). Cases ST-D-40/44/46 expect both the Close and the fade.'},
  {'id': 'ST-B-S03', 'design_words': '"Tax changed to GST (5%)." when "This customer" moves the tax back to the location tax (tax-this-customer caption)', 'prd_code': 'S9-R4, S9-R5, S9-R6', 'outcome': 'SETTLED', 'ruling': 'S9-R5 ("Tax changed back to your usual tax.") applies only when the document ends with no tax; the location has GST, so S9-R4 applies. Design and PRD agree.'},
  {'id': 'ST-B-S04', 'design_words': 'Saved addresses A to Z in every Ship To list; a newly added held address listed last until the window is saved; a saved address with no tax shows only "City, ST" on line 2; Delete confirmation buttons "Cancel" / "Delete"; Edit Asset Ship To above Notes; Taxes list A to Z after "Default Tax Settings"', 'prd_code': 'S6-R1, S6-R2, S3-R15, S7-R1, S4-R1', 'outcome': 'SETTLED', 'ruling': 'The PRD does not set these; the design is the look source where the PRD is silent (Rule 126.5). Cases follow the pictures (ST-D-08, 12, 15, 25, 52, 55).'},
  {'id': 'ST-B-S05', 'design_words': 'After shots show "Vehicle"/"VIN" on Print Work Order, no description line on Sales Tax Collected, a "Customer: All customers" filter on the asset Work Orders tab', 'prd_code': 'Release day', 'outcome': 'SETTLED', 'ruling': 'Read-me board: these come from the branch\'s age and from Bill To, not Ship To, and resolve when the branch is merged. No design case expects them; release-day library cases keep today\'s labels.'},
  {'id': 'ST-B-S06', 'design_words': 'On-screen Finance tab estimate shows Bill To | Ship To (centred) | Remit Payment To as plain blocks', 'prd_code': 'S11-R6, S11-R10', 'outcome': 'SETTLED', 'ruling': 'The Finance tab shows the estimate in the legacy-style layout; S11-R6 centres the middle block and S11-R10 says an estimate prints the current Ship To. Case ST-D-67.'}],
 'not_shown': [
  {'id': 'ST-B-N01', 'prd_code': 'S3-R3', 'state': 'Tooltips "Add Address 2" / "Remove Address 2" on the + and x', 'outcome': 'DESIGN-SILENT', 'checked': '7 Dec 2026, all 120 figures (the + and x are drawn, the tooltips are not)'},
  {'id': 'ST-B-N02', 'prd_code': 'S1-R11, S2-R7, S3-R16', 'state': 'Closing at once when nothing changed', 'outcome': 'DESIGN-SILENT', 'checked': 'caption of address-close only; no picture of a window closing'},
  {'id': 'ST-B-N03', 'prd_code': 'S3 Error Handling', 'state': 'Server refusals in red text in the window ("Enter the Ship To name, ...", "Choose a country.", "Choose a State/Province in the chosen country.")', 'outcome': 'DESIGN-SILENT', 'checked': 'strings listed on the tokens board only; no screen'},
  {'id': 'ST-B-N04', 'prd_code': 'S3-E1, S3-E2, S3-R8, S3-R13', 'state': 'Old address with an out-of-list province, address with no country, free-text State/Province for other countries, Google suggestions on Address 1 / Name', 'outcome': 'DESIGN-SILENT', 'checked': 'read-me: Google suggestions not captured (service not available on the build)'},
  {'id': 'ST-B-N05', 'prd_code': 'S4-R2, S4-N2, S4 Error Handling', 'state': 'Pre-selected tax from the same street, deleted tax, tax refusals', 'outcome': 'DESIGN-SILENT', 'checked': 'all figures'},
  {'id': 'ST-B-N06', 'prd_code': 'S5-N2, S5-E1, S5-E2, S5-R11, S5-R10', 'state': 'History mode, deleted saved address shown as one-off, invoiced while open, typing in the field, one-off duplicate refusal', 'outcome': 'DESIGN-SILENT', 'checked': 'all figures'},
  {'id': 'ST-B-N07', 'prd_code': 'S6-R5, S6-N1, S6-N2, S6-N3, S6 Error Handling', 'state': 'Fewer than 3 characters, no match, already-owned address not suggested, suggestions failing to load', 'outcome': 'DESIGN-SILENT', 'checked': 'only the "abb" state is drawn'},
  {'id': 'ST-B-N08', 'prd_code': 'S7-R7, S7-R9, S7-R10, S7-N3, S7 Error Handling', 'state': 'Asset save failing, delete resets assets, merge, asset moved, refusal text', 'outcome': 'DESIGN-SILENT', 'checked': 'all figures'},
  {'id': 'ST-B-N09', 'prd_code': 'S9-R5, S9-R7, S9-E1', 'state': '"Tax changed back to your usual tax." toast, deposits, tax in use', 'outcome': 'DESIGN-SILENT', 'checked': 'string on the tokens board only'},
  {'id': 'ST-B-N10', 'prd_code': 'S10-R1 (part sale and singular wordings), S10-R4..R8, S10-N3', 'state': 'M2 with part sales or one document, Update All result, delete of the default', 'outcome': 'DESIGN-SILENT', 'checked': 'only "1 open work order and 4 estimates" drawn'},
  {'id': 'ST-B-N11', 'prd_code': 'S1-N1, S1-R9, S1 Error Handling, S2 Error Handling', 'state': 'Counter Sale save refusal, failed saves', 'outcome': 'DESIGN-SILENT', 'checked': 'all figures'},
  {'id': 'ST-B-N12', 'prd_code': 'S12-R4 (sortable), S12-N1', 'state': 'Sort arrow / sorted report; saving the same Ship To again', 'outcome': 'DESIGN-SILENT', 'checked': 'report drawn unsorted, no sort icon on any heading'},
  {'id': 'ST-B-N13', 'prd_code': 'Stories 13, 14, 15; S8 (except toasts)', 'state': 'QuickBooks, AccountingHub, portal, Public API, defaults at creation', 'outcome': 'DESIGN-SILENT', 'checked': 'read-me "No screen, so no board"'},
  {'id': 'ST-B-N14', 'prd_code': 'S6-R2, S6-R8, S11-R5 (long text)', 'state': 'Long names, long lines and special characters', 'outcome': 'DESIGN-SILENT', 'checked': 'no long or special-character data drawn; stress cases ST-D-33, 66, 74, 75 follow the PRD and checklist line 9'}],
 'question_sheet': {'format': 'claude.ai question page (build/po-question-page/), per intake 7 Dec 2026', 'state': 'not built; the coordinator merges PO-QUESTIONS-DRAFT-A.md and PO-QUESTIONS-DRAFT-B.md'}}
SH = 'SHOWN-WHEN-DRIVEN'
tool = {
 'S3-R3|Add Address 2': ('DESIGN-SILENT', 'ST-B-N01'), 'S3-R3|Remove Address 2': ('DESIGN-SILENT', 'ST-B-N01'),
 'S3-N3|Already saved as \\[name\\]': (SH, 'drawn filled "Already saved as West Channel Kelowna Yard" (address-errors fig 4)'),
 'S5-R10|Already saved as \\[name\\]': ('DESIGN-SILENT', 'one-off duplicate on a document not drawn (ST-B-N06); field version drawn in address-errors fig 4'),
 'S4-R1|\\[tax name\\] (\\[total rate\\]%)': (SH, 'drawn filled "GST (5%)", "HST BC (12%)" (address-tax fig 1)'),
 'S4-R3|Used before in \\[ZIP/Postal\\]: \\[tax\\]': (SH, 'drawn filled "Used before in V1Y 4N7: HST BC (12%)" (address-tax-notes)'),
 'S5-R6|\\[City\\], \\[State/Province\\] · \\[tax\\]': (SH, 'drawn filled "Summerland, BC · HST BC (12%)" (wo-oneoff fig 3)'),
 'S6-R2|\\[City\\], \\[State/Province\\] · \\[tax\\]': (SH, 'drawn filled "Kelowna, BC · HST BC (12%)" (customer-list, wo-list)'),
 'S6-R8| · \\[saved address name\\]': (SH, 'drawn filled "Abbey Custom Harvesting · Drop Ship Location" (customer-other fig 1)'),
 'S6-R8|. Line 2, in gray: ': (SH, 'PRD sentence fragment; line 2 drawn grey (customer-other fig 1)'),
 'S6-R8| (Canada and the United States use the two-letter code), then ': (SH, 'PRD sentence fragment; "Smithmouth, NB" drawn'),
 "S6-R12|Copied from \\[customer\\]. Edit anything; \\[customer\\] won't change.": (SH, 'drawn filled with Abbey Custom Harvesting (customer-other fig 2, wo-other fig 2, dark-window fig 1)'),
 'S7-R3|This customer · \\[default name\\]': (SH, 'drawn filled "This customer · Penticton job site" (asset-list)'),
 'S7-R8|Ship To: \\[name\\]': (SH, 'drawn filled "Ship To: West Channel Vernon Home Yard" (asset-page fig 2)'),
 'S9-R4|Tax changed to \\[tax name\\] (\\[rate\\]%).': (SH, 'drawn filled "Tax changed to GST (5%)." / "HST BC (12%)." (wo-pick, wo-oneoff, tax-this-customer)'),
 'S10-R1|Work order \\[number\\]': (SH, 'drawn filled "Work order S2-19333" (address-open-docs)'),
 'S10-R1|Estimate \\[number\\]': (SH, 'drawn filled "Estimate S2-19351" (address-open-docs)'),
 'S10-R1|Part sale \\[number\\]': ('DESIGN-SILENT', 'ST-B-N10'),
 'S11-R2|City, State/Province ZIP/Postal': ('QUESTION-READY', 'ST-B-D01 / Q-B1 drafted, not sent: the drawn city line splits the postal code'),
 'S12-R1|\\[old\\] → \\[new\\]': (SH, 'drawn filled (wo-log, wo-change-customer fig 2)'),
 'S12-R1|\\[name\\] · \\[street\\] \\[Address 2\\] · \\[City\\], \\[State/Province\\] \\[ZIP/Postal\\]': (SH, 'drawn filled "Penticton job site · 2150 Dartmouth Drive · Penticton, British Columbia V2A 7W6" (wo-log)'),
 'S12-R4|\\[City\\], \\[State/Province full name\\]': (SH, 'drawn filled "Calgary, Alberta" (report-sales-tax fig 2)'),
}
for k, (o, w) in tool.items(): REG[k] = {'outcome': o, 'where': w}
json.dump(REG, open(os.path.join(B, '../DESIGN-DIVERGENCE-REGISTER.json'), 'w'), indent=1, ensure_ascii=False)
# Picture map: PRD code -> screenshots a tester should see (from the design cases' refs and pictures)
d = json.load(open(os.path.join(B, '../DRAFTS-DESIGN-2026-12-07.json')))
pm = {}
for c in d:
    for grp in re.findall(r'\(([^)]*)\)', c['refs']):
        for code in grp.split():
            if re.match(r'S\d+-[RNE]\d+a?$', code):
                for p in c['pictures']:
                    if p not in pm.setdefault(code, {'pictures': [], 'design_cases': []})['pictures']: pm[code]['pictures'].append(p)
                if c['key'] not in pm[code]['design_cases']: pm[code]['design_cases'].append(c['key'])
pm = dict(sorted(pm.items(), key=lambda kv: [int(x) for x in re.findall(r'\d+', kv[0])]))
json.dump({'note': 'For each PRD requirement code, the design screenshots (repo paths) a tester should compare against, and the design cases that use them. The coordinator can attach these pictures to worker A library cases with the same codes. Codes not listed have no screen in the design (see DESIGN-DIVERGENCE-REGISTER.json not_shown).', 'map': pm},
          open(os.path.join(B, 'PICTURE-MAP.json'), 'w'), indent=1, ensure_ascii=False)
print('register written; picture map codes', len(pm))
