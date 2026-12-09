import json, sys
VF = '/home/user/Manual-test-Cases/build/founder-mode/bill-to/verify-2026-12-09/'
inv = json.load(open(VF + 'DESIGN-TEXT-INVENTORY-2026-12-09.json'))
rows = inv['rows']
F = ('OUT-OF-SCOPE', 'Board frame text (frame label, picture alt text, section heading or page title), not a word the product shows on screen; the screen it names is classified in the visual inventory.')
P = ('OUT-OF-SCOPE', 'Describes the production (before) picture: today\'s screen, unchanged by Bill To; used only as the before-comparison in the cases that attach it.')
N = ('OUT-OF-SCOPE', 'Design author\'s note about how or when the picture was taken (reshoot, accuracy check, data set up for the shot); no product behaviour.')
D = ('DATA', 'Sample record data of the design\'s test data (work order numbers, customer names, amounts).')
def C(*ids, note=''):
    return ('COVERED', ', '.join(str(i) for i in ids) + ((' - ' + note) if note else ''))
M = {}
def put(idx, val):
    for i in (idx if isinstance(idx, (list, range)) else [idx]):
        M[i] = val
# ---- AssetTab
put([0,1,3,4,5,8,9,12,13,14,16,18,19,22,26,27,31,32], F)
put(2, P); put(20, P)
put(6, C(10005417)); put(7, C(10005412)); put(10, C(10005413, 10000816)); put(11, C(10000819))
put(15, C(10005414)); put(17, C(10000816, 10005414)); put(21, C(10005415))
put(23, ('OUT-OF-SCOPE', 'Asset page on a phone: after picture is byte-identical to production (md5 da2bcd09...), nothing Bill To is visible (ruling V58, 9 Nov 2026, kept).'))
put(24, ('OUT-OF-SCOPE', 'Same as row 23: phone asset page unchanged.'))
put(25, D)
put(28, C(10005416)); put(29, C(10005416)); put(30, C(10005425, 10005482, note='sideways scroll inside the table accepted by Chris Ward, sheet answer 10 (2 Dec 2026)'))
put(33, C(10005416, note='record names are DATA'))
put(34, C(10000825, 10005417, note='caption says "loaded row"; PRD v27 S14-R6 says "not only those loaded so far" - settled by the PRD (question 14 withdrawn 1 Dec 2026 as answered by PRD v21); cases follow the PRD'))
# ---- BillJob
put([35,37,39,40,42,43,45,46,49,50,53,54,58,59,60,62,63,65,67,69,71,73,75,76,77,79,82,85,87,88,90,94,95,96,100,102,104,106], F)
put([36,41,51,64,68,72,78], P)
put([52,57,81,84,86,89,93,99], N)
put(38, C(10005373, 10000659)); put(44, C(10005374)); put(47, C(10005374)); put(48, C(10005375, 10000691))
put(55, C(10005382, 10000725, note='the Change Customer icon itself is production\'s control (look OUT-OF-SCOPE, ruling V26 9 Nov 2026); 10005382 checks it is still shown'))
put(56, C(10005321, 10000725)); put(61, C(10005379, 10000807)); put(66, C(10005376)); put(70, C(10005377, 10000666))
put(74, C(10005378)); put(80, C(10005371)); put(83, C(10000661, 10000660))
put(91, C(10005373, 10005473, note='the cut name without "..." is superseded by PRD v22 S3-R10 and the design\'s own note (row 92)'))
put(92, C(10005473)); put(97, C(10005473)); put(98, C(10005473, 10005522))
put(101, C(10005474)); put(103, C(10005474, 10000685)); put(105, C(10005472))
# ---- Blocked
put([107,109,110,112,115,117,121,122,124,125,127,130,131,132,134,138,139,143,144,146,150,153,154,155,158], F)
put([111,116,133,145], P)
put([128,142,157], N)
put(152, ('OUT-OF-SCOPE', 'Shot note. The tooltip\'s place at the bottom left of the window is the open design-vs-library point in QUESTIONS-C.md question 2; the tooltip words are COVERED 10005382.'))
put(108, C(10005385, 10000718)); put(113, C(10005386)); put(114, C(10005386))
put(118, C(10000737, note='Create Invoice tooltip M2 is not drawn (design-silent); the behaviour case quotes the PRD'))
put(119, C(10005429)); put(120, C(10005387)); put(123, C(10005372)); put(126, C(10005430))
put(129, C(10005384, 10000682, 10000713, note='board intro; its behaviour sentences: toast for everyone, button only with permission, no lock message in history mode'))
put(135, C(10005380)); put(136, C(10005380)); put(137, C(10000682))
put(140, C(10005381)); put(141, C(10000713, 10005315, 10005421))
put(147, C(10005382)); put(148, C(10005382, 10005321)); put(149, C(10005382)); put(151, C(10005383, 10000700))
put(156, C(10005384, 10000677)); put(159, C(10005384)); put(160, C(10005384, note='tooltip place: QUESTIONS-C.md question 2'))
# ---- DefaultBillTo
put([161,163,167,169,170,172,175,178,179,182,185,188,191,192,193,197,198,199,201,202,204,207,208,209,210,212], F)
put([171,183], P)
put([180,186,190,203], N)
put(162, C(10005362, note='production card shown as the look of a customer that bills itself'))
put(164, C(10005361)); put(165, C(10005362, 10000635)); put(166, C(10005422, 10005363))
put(168, C(10005427, 10005483)); put(173, C(10005364, 10005411)); put(174, C(10000641, 10005370))
put(176, C(10005366)); put(177, C(10005366)); put(181, C(10005367)); put(184, C(10005368))
put(187, C(10005368, 10000654)); put(189, C(10005369)); put(194, C(10005355)); put(195, C(10005355))
put(196, C(10005356, 10000642)); put(200, C(10005357)); put(205, C(10005358)); put(206, C(10005358))
put(211, C(10005360, 10005312))
# ---- DeletePayer
put([213,214,217,218,220,221,224,226,229,231], F)
put([215], P)
put(232, ('OUT-OF-SCOPE', 'Phone delete confirmation is production\'s unchanged window; Story 12 is desktop only by rule (ruling BT-S04 / V52, 9 Nov 2026, kept).'))
put(216, C(10005409)); put(219, C(10005409)); put(222, C(10005409, 10000794)); put(223, C(10005409))
put(225, C(10005410, 10005423)); put(227, C(10005411, 10000795)); put(228, C(10005411)); put(230, C(10005411))
# ---- GettingPaid
put([233,237,240,241,242,243,245,246,249,251,252,254,256,260,261,266,267,269,270,272,273,274,277,281,282,284,285,286], F)
put([238,244,268,275,278,287], P)
put(236, ('OUT-OF-SCOPE', 'Portal placeholder: "Not shown" note, not a product screen (the portal is not drawn; Story 16 behaviour is in the Customer portal cases 10000832-10000839, 10005188, 10005345).'))
put(234, C(10005404, 10000768, 10000769)); put(235, C(10005404, 10000770))
put(239, C(10005370)); put(247, C(10005405)); put(248, C(10005405, 10005181, 10005182))
put(250, C(10005407)); put(253, C(10005406, 10000789)); put(255, C(10005408))
put([257,258,259], ('COVERED', '10000792, 10005480 - the design row shows the M7 window as built on 2 Dec ("Reverse the deposit before reversing.", "Open Deposits"); PRD v26/v27 M7 and S11-R5a replaced both after Chris Ward\'s ruling (Slack 8 Dec 2026, answer 5; PRD change log 7 Dec). Cases follow the PRD and name the picture as out of date (PO-RULED).'))
put(262, C(10005402, note='production headings Date, Type, No., Memo, Total, Balance, Status, Action are the expected headings when no row is billed for someone else'))
put(263, C(10005401)); put(264, C(10005401, 10000781, note='the caption and PRD v27 S10-R6 say "Customer"; the current pictures read "Service For": QUESTIONS-C.md question 1'))
put(265, C(10005402, 10000782)); put(271, C(10005431)); put(276, C(10005403))
put(279, C(10005403, 10000779)); put(280, C(10000780, note='refusal not drawn (design-silent)')); put(283, C(10005402, 10000774))
# ---- Main (cover)
put([288,289,291,293,295,297,299,301,302,303,304,305,306,308,309], F)
put([290,292,294,296,298,300], ('OUT-OF-SCOPE', 'Cover index of a page; every board of that page is classified row by row in the visual inventory.'))
put(307, ('OUT-OF-SCOPE', 'Cover note on board widths (1440, 1600, 390); the design cases use these widths (see the visual inventory, section D).'))
put(310, ('OUT-OF-SCOPE', 'Not drawn: portal (Story 16 behaviour cases 10000832-10000839 quote the PRD).'))
put(311, ('OUT-OF-SCOPE', 'Not drawn: no screens (Stories 17-19 behaviour cases quote the PRD).'))
put(312, C(10000848, 10000851, note='no screen; Story 18 behaviour cases'))
put(313, ('OUT-OF-SCOPE', 'Not drawn: data-only flows (Stories 6, 11 behaviour cases).'))
put(314, N)
put(315, ('OUT-OF-SCOPE', 'Internal and No Charge work orders wait on Internal Work Orders (Story 15; folder "Held on Internal Work Orders - 26.50.0", worker A\'s scope).'))
put(316, ('OUT-OF-SCOPE', 'Credit Terms and Split Representatives fields seen in the pictures belong to other features (Bill To PRD Out of Scope).'))
# ---- ServiceFor
put([317,318,320,322,324,326,327,329,330,332,334,335,337,338,340,341,343,344,346,347,350,352,356,358,359,360,361,363,365,367,369,370,373,376,377,379], F)
put([319,323], D)
put([362,366], P)
put(321, C(10005392, 10005335)); put(325, C(10005394, 10005395, 10000764))
put(328, C(10005396)); put(331, C(10005397)); put(333, C(10005398)); put(336, C(10005399))
put([339,342,345,348], ('OUT-OF-SCOPE', 'Ship To is a later release; PRD v27 S8-R9: "In this release no document prints a Ship To." The future renders are not this release\'s look.'))
put(349, C(10005388, 10000753)); put(351, C(10005396, 10005397, 10000766)); put(353, C(10005388, 10005389))
put(354, C(10005390, 10000926)); put(355, C(10005391, 10005338, 10005339)); put(357, C(10005398))
put(364, C(10005388)); put(368, C(10005389, 10005333)); put(371, C(10005524, 10005479)); put(372, C(10005524, 10005389))
put(374, C(10005525, 10005478))
put(375, ('CASE-NEEDED', 'Remit Payment To is COVERED by 10005478/10005479; estimates, part sale invoices and the batch invoice have no province-and-postal-code case: new drafts NEW-D-88, NEW-D-89, NEW-D-90 (PRD v27 S8-R3a, S8-R8). "The shop address" part differs from the design\'s own modern pictures (the shop header prints "Calgary, Alberta" and "T2C 4M5" on two lines): QUESTIONS-C.md question 3.'))
put(378, C(10005390)); put(380, C(10005391))
# ---- canvas.json
put([381,383,384,385,386,387,388], F)
put(382, ('OUT-OF-SCOPE', 'Name of the design-system library the boards use; its always/never sentences are classified in the visual inventory, section E.'))
# rows already in a case (389..423)
for i, r in enumerate(rows):
    if r['in_a_case'] and i not in M:
        M[i] = ('COVERED', 'already named in a live case (tool match); frame label of a picture whose screen is classified in the visual inventory')
missing = [i for i in range(len(rows)) if i not in M]
if missing:
    print('UNCLASSIFIED', missing); sys.exit(1)
for i, r in enumerate(rows):
    r['class'], r['reason'] = M[i]
inv['classified'] = '2026-12-09, worker C (Bill To full source verification); every row assigned by hand in _c_tools/classify_text.py'
inv['counts'] = {}
for r in rows:
    inv['counts'][r['class']] = inv['counts'].get(r['class'], 0) + 1
inv['counts']['UNCLASSIFIED'] = 0
json.dump(inv, open(VF + 'DESIGN-TEXT-INVENTORY-2026-12-09.json', 'w'), indent=1, ensure_ascii=False)
with open(VF + 'DESIGN-TEXT-INVENTORY-2026-12-09.md', 'w') as o:
    o.write('# Design text inventory - Bill To design 1796737277-68ef (9 Dec 2026)\n\n')
    o.write('Tool: `build/testing-tools/design_text_inventory.py --design design-current/project --cases _c_cases --owner 4` (375 live cases as snapshots). ')
    o.write(f"Files read: {len(inv['files_read'])} (8 boards + canvas.json). Distinct texts: {len(rows)}. Classes: " + ', '.join(f'{k} {v}' for k, v in inv['counts'].items()) + '.\n\n')
    o.write('The boards hold only captions, labels and picture frames; the on-screen words of the 150 pictures are inventoried screen by screen in `DESIGN-VISUAL-INVENTORY-2026-12-09.md`.\n\n')
    o.write('| # | Text | First seen | Class | Case ids / reason |\n|---|---|---|---|---|\n')
    for i, r in enumerate(rows):
        t = r['text'].replace('|', '/')
        o.write(f"| {i} | {t[:160]} | {r['where'].split('/')[-1]} | {r['class']} | {r['reason'].replace('|','/')} |\n")
print(inv['counts'])
