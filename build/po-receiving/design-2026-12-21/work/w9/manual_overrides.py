# Per-row decisions for the rows no rule settled (W9 read each one; 21 Dec 2026).
OOS_ANN = "design annotation (board note) or prototype-only text, read in full; behaviour it describes is in the PRD, any difference is in the register"
FRAG = "code fragment: a piece of a run-time sentence in the master code; the assembled sentence as drawn on a board is classified on its own row"
G = {
 ("OUT-OF-SCOPE", "page frame (top bar search, user menu, left-menu heading) kept as today"): [358, 361, 362],
 ("OUT-OF-SCOPE", OOS_ANN): [902,1228,1240,1243,1245,1247,1248,1253,1256,1265,1274,1284,1291,1295,1310,1337,1346,1358,1365,1424,1426,1430,1431,1432,1434,1435,1436,1438,1440,1441,1443,1444,1447,1448,1452,1453,1455,1456,1471,1475,1478,1483,1484,1485,1490,1862,1863,1875,1948,1960,1966,1968,1971,1973,2001,2036,2039,2070,3037,3038,3039,3041,2823],
 ("OUT-OF-SCOPE", FRAG): [2260,2266,2271,2272,2277,2280,2294,2298,2301,2302,2311,2315,2333,2334,2340,2341,2342,2348,2349,2350,2358,2361,2377,2391,2403,2404,2405,2409,2436,2438,2441,2455,2466,2514,2516,2558,2559,2560,2566,2567,2577,2587,2617,2619,2655,2659,2660,2702,2703,2709,2712,2717,2718,2719,2738,2739,2754,2756,2762,2764,2771,2776,2789,2839,2843,2850,2852,2853,2867,2871,2881,2887,2901,2902,2908,2910,2912,2267,2380,2381,3028,2494],
 ("DATA", "sample record, number, date or history row"): [561,618,632,752,899,1251,1451,1460,1712,1755,2052,2510],
 ("PRD:AS-TODAY", "today's screen kept as today (work order record, Inventory columns, work order log, delete work order); W8 covers what must not change"): [611,629,630,631,635,640,643,872,874,1312,1317,1323,1580,1930,2026,2027,2269,2273,2636,2622,3023,3025],
 ("PRD:S2-R14", "the order message the PRD words (\"Ordered 4 parts on PO …\")"): [579],
 ("PRD:S3-R14", "saved-as-draft message (PRD §8 \"PO [po number] is saved as a draft.\")"): [651],
 ("PRD:S14-R1", "edit rule kept as today (\"as today, the number can't be edited once …\")"): [719,759,2365,2367],
 ("PRD:S1-R48", "Add Part permission and messages (S1-R48: adding needs Vendor and order management › Create & Edit)"): [775],
 ("PRD:S12-R1,S12-R9", "work order completion / receive-later messages (Require Receiving Parts Before Completion, as today with the PRD's receive-later rule); story workers cover them"): [869,1594,1994,2496],
 ("PRD:S8-R17", "part sale messages while a vendor receipt is outstanding (S8-R17 §8)"): [1999,2493,2499],
 ("PRD:S3-R5", "discard-draft message: the number is never reused (S3-R5)"): [2015],
 ("PRD:S5-R5", "cancel confirmation title (S5-R5 \"Cancel the [N] [part] not yet received?\")"): [2017],
 ("PRD:S5-R20", "delete-part warning on a placed vendor order (S5-R20 §8)"): [2037,2042,2043],
 ("PRD:S15-R24", "PO history events (S15-R24)"): [2084,2085,2088],
 ("PRD:S6-R25", "hover names on today's bulk receive page as SV-14242 updates it (S6-R25)"): [2101,2102,2111,2112,2114,2115,2119],
 ("PRD:S14-R8", "alternate number conflict message (S14-R8 / S14-E3)"): [2692],
 ("PRD:S6-R2", "one-vendor message (S6-R2 \"a vendor invoice is for one vendor\")"): [2716],
 ("PRD:S11-R20", "freight line message (S11-R20)"): [2726,2727],
 ("PRD:S1-R21", "pieces of the \"Still needed: [fields].\" tooltip (S1-R21)"): [2422,2423],
 ("PRD:S6-R1", "\"Show other waiting\": Receive from a part ticks the other waiting parts of the same vendor (S6-R1)"): [2723],
 ("PRD:S5-R10,S2-R32", "PO detail quantity change controls (Change Quantity / Confirm Quantity)"): [2922,2923],
 ("PRD:S13-R39,S13-R53", "printed-total correction texts (location shares above the printed total)"): [2861],
 ("PRD:S2-R4,S2-R29", "Add Part on PO detail search box"): [2055],
}
C = {
 "PR-D-23": [368], "PR-D-21": [442, 2695], "PR-D-04": [443],
 "PR-D-31": [526,527,530,531,533,534,542,562,568,570,658,2530,2532,2533,2539,2666],
 "PR-D-22": [674], "PR-D-54": [755,757], "PR-D-78": [1309,1908], "PR-D-55": [1409,2924], "PR-D-39": [1534],
 "PR-D-52": [1737,1738,2938], "PR-D-37": [1810,1839], "PR-D-34": [1812,1897,2623,2624,2628], "PR-D-79": [1860],
 "PR-D-46": [2133,2138,2154,2809,2918], "PR-D-15": [2254,2255], "PR-D-20": [2874,2875], "PR-D-43": [2916],
 "PR-D-47": [2930,2931,2932], "PR-D-50": [2812,2813,2625,2626,2593,2632], "PR-D-01": [2677],
}
S = {
 "D-28": [387], "D-27": [1244,1246], "D-29": [437,670,2242,2253,2568,2569,2700,2808,2817,2629,2540,2527,2919],
 "D-25": [2216,2218,2470,2471,2549,2927], "D-24": [2286,2613,2681,2682,2715,2747,2830], "D-30": [1715,1782], "D-31": [2531], "D-16b": [2802],
}
MANUAL = {}
for (cls, why), ids in G.items():
    for i in ids: MANUAL[i] = (cls, why, "")
for key, ids in C.items():
    for i in ids: MANUAL[i] = ("CASE-NEEDED", "label or hover name on the screen this design case drives; checked by eye against its design picture", key)
for did, ids in S.items():
    for i in ids: MANUAL[i] = ("SPEC-CONFLICT", "differs from the PRD or has no PRD wording; see the register row", did)
