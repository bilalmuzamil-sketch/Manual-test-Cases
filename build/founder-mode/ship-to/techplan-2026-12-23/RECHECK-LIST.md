# Ship To: tests to check again after tech plan revision 11 (Phase 11, build c9e7e74 or later), 23 Dec 2026

## Edited in TMS on 23 Dec 2026 (QA lead: "Yes, do both for Ship To"): verify again
- C10007815 Edit Address keeps a saved Default Tax Settings and shows only the hint

## The app's behaviour changes here: check again
- C10007807 A Ship To tax can be deleted straight after its only work order is deleted
- C10007829 A Ship To tax can be deleted straight after its only part sale is deleted
- C10007830 In history an older version with no customer address uses the current one
- C10007847 The update question lists the documents you can't edit first
- C10007848 More than 10 documents show the first 10 and a blue Show all link
- C10007850 Update All is refused when more than 500 documents use the address

## Same screens were touched, result should stay the same: check again
- C10007820 Deleting one of two work orders on a Ship To tax keeps the tax in use
- C10007849 Exactly 10 documents are all listed, with no Show all link
- C10007851 Update All still works with exactly 500 documents
- C10005723 A document at a location the user cannot reach keeps the old address
- C10005724 When no listed document can be edited Update All is hidden
- C10005827 Design: Editing an address open documents use asks Update them too
- C10005828 Design: Documents the user cannot edit show a grey note and no Update All
- C10005600 The same postal code on another street shows a gray Used before hint
- C10005601 No Used before hint shows for the tax that was pre-selected
- C10005880 Without Work orders Create & Edit no Used before hint shows under Taxes
- C10005817 Design: Used-before hint shows in grey under Taxes
- C10005623 In history mode a different Ship To shows read-only
- C10005624 In history mode a This customer Ship To is not shown
- C10007803 In history mode a Ship To equal to the customer's own address is not shown

## New tests, in TMS and in run 70 since 23 Dec 2026: verify
- C10007881 No Used before hint when the pre-selected tax was used on two streets
- C10007882 A tax that comes with a picked suggestion is not replaced by an earlier tax
- C10007883 A document you can't edit is in the first 10 even when it was made last
- C10007884 The update question starts with 10 documents again each time it opens
- C10007885 In history an older version shows a Ship To at another place, read-only

## Edit Customer closes at once when nothing changed (step 4 corrected 23 Dec 2026): verify again on any build with Ship To
- C293, C294, C295 (Automated), C296, C297, C298, C299 (default shop supplies; Core app cases, not in run 70)

PO questions 46 to 49 are on Chris's page since 23 Dec 2026.

## Added from the build verification session's own list (its FINDINGS-2026-12-23.md): same screens, check again on the Phase 11 build
- C10005538, C10005539, C10005604, C10005700, C10005714, C10005715, C10005716, C10005717, C10005718, C10005719, C10005726, C10006538, C10007805, C10007806, C10007813, C10007816, C10007819, C10007821
