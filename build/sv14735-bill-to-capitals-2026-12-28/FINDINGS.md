# SV-14735 - Bill To field changes the capitals of a customer's name
PASSED on staging 28 Dec 2026, comment 84975. API mode, silent recording, no technical section (QA lead). QA assignee Mudassir Qamar (passed on the QA branch the same day); the QA lead asked for the staging check. Status now Ready for Production.
Recall: bill to, part sale, reverse invoice -> used playbook X (part sale), BJ (Bill To picker), lib from billto-regression-watch.
Builds: staging v26.52.3-2d406f1 (= merge of PR #5377), production v26.52.3-3072461 (Bill To is live there, still capitalizes = the before).
Powertools plan read later the same day (key saved again); its 4 uncovered cases were run and passed (checks 13-16, comment 84975 updated). Every plan item now has an observed result.
Cells observed (rendered text + computed text-transform): 8 jobs on both sites; list pick lower/mixed/self on WO and part sale; reload; long-name hover; locked hover; reversed invoice; customer page; window open/pick/save; New + Edit Customer; technician read-only (open + invoiced); part sale at 390 px; Ship To typed name.
Not Bill To screens: phone work order view has no customer card; New Work Order's Customer field still capitalizes (out of scope per handoff).
Data: seed.py output - staging S2-58681..58685, P2-3300..3302; production S11-2284..2288, P11-120..122 (Inventory 2). S2-58685 invoice reversed.
False alarms of mine, resolved: list search looked empty (the New Line / Add Part window opens by itself on an empty job and took the typing); part sale field looked stale (it updates 1 to 2.6 s after saving).
Annotation check: 8 marks, 8 boxes viewed in the full picture, all clean. Film 28.7 -> 20.2 s.
Extra data: S2-60376, S2-60377 ($10 deposit DEP-5316), P2-3330, P2-3331. On a phone, tapping an editable Bill To opens its list, which shows the full long name.
