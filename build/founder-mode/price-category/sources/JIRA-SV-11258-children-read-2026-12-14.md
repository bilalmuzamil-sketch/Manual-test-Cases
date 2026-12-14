# Epic SV-11258 tickets, full text, read 2026-12-14 (Jira, markdown)


## SV-10134 — Parts Alphabetical Sort - Story 1 - Categories, Sort By Name
Type Story · Status Open · Updated 2026-10-27T03:53:47.342-0500

## Summary

Make the Name and QuickBooks Products and Services columns on Settings, Parts, Categories actually sort, load the whole list so the sort covers it, and keep the user's chosen sort through a reload and a search.

## Context

The Name header on Categories already looks sortable and already shows a sort arrow, but clicking it does nothing. The list also loads a page at a time, so any sort would only cover the rows already fetched. The Default category is pinned to the top of this list by the server today and stays pinned: that is production behaviour and this feature does not change it.

## Requirements

* S1-R1: The Name column header is sortable.
* S1-R2: When the page first opens, the list is sorted by name in ascending order, A to Z.
* S1-R3: The name sort ignores whether letters are upper case or lower case, and compares numbers inside a name as numbers, so Tier 9 comes before Tier 10.
* S1-R4: When the page first opens, the Name column header shows an ascending arrow.
* S1-R5: When the user clicks the Name header while the sort is ascending, the list re-sorts into descending order, Z to A.
* S1-R6: When the user clicks the Name header while the sort is descending, the list re-sorts into ascending order, A to Z.
* S1-R6a: Every further click on the Name header flips the direction again. There is no third state.
* S1-R5a: When the user clicks the Name header while another column is sorted, the list sorts by Name, A to Z, with the Default category still first.
* S1-R7: The Name column header arrow always shows the direction that is currently applied.
* S1-R8: The sort covers every category, not only the categories already visible on screen.
* S1-R9: The QuickBooks Products and Services column header is sortable.
* S1-R10: When the user clicks the QuickBooks Products and Services header while that column is not sorted, the list sorts by that column in ascending order, A to Z.
* S1-R11: When the user clicks that header again, the list re-sorts into descending order, Z to A.
* S1-R11a: A third click re-sorts the list A to Z, the same as the first click. Every further click flips the direction again.
* S1-R12: The QuickBooks Products and Services sort ignores whether letters are upper case or lower case, and compares numbers inside a value as numbers.
* S1-R13: Only one column is sorted at a time.
* S1-R14: While the QuickBooks Products and Services column is the column being sorted, the Name column header shows no arrow.
* Sort arrows: at rest, only the column being sorted shows an arrow. Hovering any other sortable header shows a faint arrow as a hint, as every ShopView table does today.
* S1-R15: When the list reloads in place, the sort the user chose stays applied, in the same direction, and the header arrow stays where it was.
* S1-R15a: Switching location while on the page keeps the sort, the same as a reload in place. If the QuickBooks Products and Services column is sorted and the new location has no QuickBooks connection, the column is not shown and the list returns to Name, A to Z, with the arrow on Name.
* S1-R16: Opening the page afresh returns the list to name ascending, whatever sort was applied last time. A browser refresh, or coming back with Back, counts as opening afresh; the search term is kept, as it is today.
* S1-R17: Every category shows a value in the QuickBooks Products and Services column. A category that has never been mapped shows the word Parts there, which is what the page shows today and does not change. That column therefore has no empty state, no row is moved to the bottom of it, and a category showing Parts because it is unmapped sorts under P in the same run as a category whose mapping is genuinely named Parts. The two are indistinguishable in the list, by design.
* S1-R18: Typing a search term keeps the sort. The rows that match the term are shown in the order the current sort produces.
* S1-R19: The Default category is always the first row in the list. It holds that position under the Name sort and under the QuickBooks Products and Services sort, in ascending and in descending order alike, and it holds it after a reload in place. When a search term is typed it is first whenever it is among the matching rows; a term that does not match its name leaves it out of the results, as today, and it is never forced into them. This is the behavior the Categories list has in production today and it does not change.
* S1-R20: Every category other than the Default category sorts beneath it, following the rules in S1-R2 through S1-R18. The Default category is not compared against the other rows; it is placed first and the remainder are sorted.
* S1-R21: The Default category keeps its Default badge in every sort.
* S1-N1: If the shop is not connected to QuickBooks, the QuickBooks Products and Services column is not shown, and no sort is available for it.
* S1-N5: If the connection cannot be checked, the column is not shown and the user is told once: "Unable to check QuickBooks connection. Please try again." That is the only message shown for the failure: the app's generic error message for the same failed request is suppressed, so the user never sees two. The list itself still loads and the Name column still sorts. An expired sign-in, or a user without access to integrations, is not a failed check: the app's usual sign-out or permission handling applies, and this message does not show.
* S1-N2: If no categories exist, the Name column header still renders as sortable and still shows the ascending arrow. A shop cannot reach this state through the app, because the Default category cannot be deleted. Test it only where such a shop already exists.
* S1-N3: If the user does not have the Settings - Parts permission, the user cannot open the Categories page.

## Acceptance Criteria

- [ ] Given the Categories page opens, then the list is in name order A to Z and the Name header shows an ascending arrow.
- [ ] Given the Categories page opens, then the Default category is the first row, above every other row whatever its name.
- [ ] Given the Name header is clicked, then the order reverses to Z to A, the arrow flips, and the Default category is still the first row.
- [ ] Given the Name header is clicked repeatedly, then each click flips the order between Z to A and A to Z, the arrow follows it, and the list never returns to an unsorted state.
- [ ] Given a shop with more categories than one page, then the sort covers every category and not only the ones fetched so far.
- [ ] Given categories named "Tier 9" and "Tier 10", when sorted ascending by name, then "Tier 9" comes before "Tier 10".
- [ ] Given categories named "Zinc" and "alternator", when sorted ascending by name, then "alternator" comes before "Zinc".
- [ ] Given the QuickBooks Products and Services header is clicked, then the list sorts by that column, its arrow is shown, and the Name header shows no arrow.
- [ ] Given the QuickBooks Products and Services header has been clicked twice (A to Z, then Z to A), when it is clicked a third time, then the list is sorted A to Z again, the same order as the first click, and there is no third, unsorted state.
- [ ] Given a category that has never been mapped, then its QuickBooks Products and Services cell reads "Parts" and it sorts under P with any category mapped to a service of that name.
- [ ] Given a sort is applied, when a category is created, edited or deleted and the dialog closes, then the list reloads and the same sort and arrow are still applied.
- [ ] Given a sort is applied, when a search term is typed, then the matching rows are shown in that same sort order.
- [ ] Given a sort was applied, when the user navigates away and returns, then the list is back to name ascending.
- [ ] Given the shop is not connected to QuickBooks, then that column and its sort are absent and the Name column still sorts.
- [ ] Given the QuickBooks Products and Services column is sorted, when the Name header is clicked, then the list sorts by Name A to Z with the Default category first.
- [ ] Given a sort is applied, when the user switches location on the page, then the same sort and arrow are still applied.
- [ ] Given the QuickBooks Products and Services column is sorted, when the user switches to a location with no QuickBooks connection, then that column is hidden and the list is sorted by Name A to Z with the arrow on Name.
- [ ] Given a sort and a search term are applied, when the browser is refreshed, then the list is back to name ascending and the search term is still there.
- [ ] Given the QuickBooks check fails because the sign-in has expired, then the user goes through the usual sign-out and the QuickBooks message is not shown.

## UI/UX

Design: [Parts List Sorting - Design Canvas](https://claude.ai/artifact/UMNdojKWhYhRyJrjdgZa4P)

## PRD

[Parts Alphabetical Sort: Categories & Pricing - Product Requirements](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/578781186/Settings+Pricing+And+Categories+Sorting)

**Comment 78103, Vladimir Tomovic, 2026-10-07T06:10:33.284-0500:** **Test cases for SV-10134** - TestRail section Founder Mode (September 2026) (§20434), run [R495](https://shopview.testrail.io/index.php?/runs/view/495). 10 case(s): 7 for automation, 3 manual. 10 case(s) are not in a run yet; they link to the case.

**Automation (7: 0 automated, 7 planned)**

* [C154726](https://shopview.testrail.io/index.php?/cases/view/154726) Categories opens sorted by Name A to Z, with an up arrow - _automation planned_ - not in a run yet
* [C154727](https://shopview.testrail.io/index.php?/cases/view/154727) Clicking Name switches A to Z and Z to A, ignoring capitals, numbers in order - _automation planned_ - not in a run yet
* [C154730](https://shopview.testrail.io/index.php?/cases/view/154730) Categories keeps its sort after a reload, a fresh open goes back to Name A-Z - _automation planned_ - not in a run yet
* [C154731](https://shopview.testrail.io/index.php?/cases/view/154731) Typing a Categories search term keeps the current sort - _automation planned_ - not in a run yet
* [C154733](https://shopview.testrail.io/index.php?/cases/view/154733) The Default category stays first, with its badge, under every sort - _automation planned_ - not in a run yet
* [C154734](https://shopview.testrail.io/index.php?/cases/view/154734) Without QuickBooks the column is hidden, a failed check shows one message - _automation planned_ - not in a run yet
* [C154735](https://shopview.testrail.io/index.php?/cases/view/154735) An empty Categories list can still be sorted, no permission blocks it - _automation planned_ - not in a run yet

**Manual (3)**

* [C154728](https://shopview.testrail.io/index.php?/cases/view/154728) QuickBooks Products And Services column sorts A to Z, then Z to A - _QuickBooks (QBO E2E is blocked)_ - not in a run yet
* [C154729](https://shopview.testrail.io/index.php?/cases/view/154729) Only one Categories column is sorted at a time - _QuickBooks (QBO E2E is blocked)_ - not in a run yet
* [C154732](https://shopview.testrail.io/index.php?/cases/view/154732) Unmapped categories show Parts in the QuickBooks column and sort under P - _QuickBooks (QBO E2E is blocked)_ - not in a run yet

_"automated" = a Playwright E2E test exists (latest result shown); "automation planned" = assigned for automation, not written yet. Results are from sv9667 (PR #3369 build)._

**Comment 78692, Chris Ward, 2026-10-14T11:13:57.699-0500:** Updated this to match the PRD as of today, after Bilal's QA questions. Clicking Name while the QuickBooks column is sorted gives A to Z with the Default category still on top. Switching location keeps the sort, and if QuickBooks was sorted and the new location isn't connected, it drops back to Name A to Z. A browser refresh starts the sort over but keeps the search. An expired sign-in isn't a failed QuickBooks check, so it gets the normal sign-out and not our message. Unsorted headers show the faint hover arrow like every other table. Added acceptance criteria for each. S1-R5a, S1-R15a, S1-R16, S1-N5, S1-N2


## SV-10135 — Parts Alphabetical Sort - Story 2 - Pricing Matrices, Sortable Column
Type Story · Status Open · Updated 2026-10-27T03:53:47.687-0500

## Summary

Make the Matrix Category column on the Pricing Matrices tab sortable, show the arrow for the direction applied, keep the sort through a reload, and put one space before the tab's record count.

## Context

This tab already opens in alphabetical order, so the order itself is not what changes. What changes is that the header sorts, says which direction is applied, and holds that choice through an edit. The default matrix is not pinned on this tab and stays unpinned, which is deliberately different from the Categories list in Story 1: both keep the behaviour they have in production.

## Requirements

* S2-R1: The Matrix Category column header is sortable.
* S2-R2: When the tab first opens, the list is sorted by matrix name in ascending order, A to Z.
* S2-R3: The sort ignores whether letters are upper case or lower case, and compares numbers inside a name as numbers.
* S2-R4: When the tab first opens, the Matrix Category column header shows an ascending arrow.
* S2-R5: When the user clicks the header while the sort is ascending, the list re-sorts into descending order, Z to A.
* S2-R6: When the user clicks the header while the sort is descending, the list re-sorts into ascending order, A to Z.
* S2-R6a: Every further click flips the direction again. There is no third state.
* S2-R7: The column header arrow always shows the direction that is currently applied.
* S2-R8: When the list reloads in place, the sort the user chose stays applied and the header arrow stays where it was. Switching location on the page keeps it too.
* S2-R8a: Switching to the Fixed Rules tab and back keeps this tab's sort.
* S2-R9: Opening the page afresh returns the list to matrix name ascending. A browser refresh, or coming back with Back, counts as opening afresh; the search term is kept.
* S2-R10: The tab label reads Pricing matrices (N).
* S2-R11: One space separates the label text from the opening parenthesis.
* S2-R12: N is the total number of pricing matrices loaded for the tab.
* S2-R13: The default pricing matrix is not pinned. It sorts in the position its name gives it, in both directions, and keeps its Default badge there. This is the behavior the Pricing Matrices tab has in production today and it does not change. It is deliberately different from the Categories list, where the Default row is pinned first per S1-R19.
* S2-N1: If no pricing matrices exist, the Matrix Category column header still renders as sortable and still shows the ascending arrow. The table shows its standard empty state. A shop cannot reach this state through the app, because the default matrix cannot be deleted from the screen. Test it only where such a shop already exists.
* S2-N2: If the user does not have the Settings - Parts permission, the user cannot open the Pricing page.

## Acceptance Criteria

- [ ] Given the Pricing Matrices tab opens, then the list is in matrix name order A to Z and the header shows an ascending arrow.
- [ ] Given the header is clicked, then the order reverses and the arrow flips.
- [ ] Given the header has been clicked twice (Z to A, then A to Z), when it is clicked a third time, then the list is Z to A again, the same order as the first click, and there is no third, unsorted state.
- [ ] Given matrices whose names differ only by case, then they sort together rather than every capital ahead of every lower-case name.
- [ ] Given the default matrix, then it appears in the position its name gives it, carrying its Default badge, and is not pinned to the top.
- [ ] Given a sort is applied, when a matrix is created, edited or deleted, then the list reloads with that same sort and arrow still applied.
- [ ] Given a sort was applied, when the user navigates away and returns, then the list is back to matrix name ascending.
- [ ] Given the tab label is read, then it reads "Pricing matrices (N)" with exactly one space before the parenthesis, where N is the number of matrices loaded.
- [ ] Given a shop with no pricing matrices, then the header still renders as sortable with an ascending arrow and the standard empty state is shown.
- [ ] Given a sort is applied on this tab, when the user switches to Fixed rules and back, then this tab's sort and arrow are unchanged.
- [ ] Given a sort is applied, when the user switches location on the page, then the same sort is still applied.
- [ ] Given a sort is applied, when the browser is refreshed, then the list is back to matrix name ascending and any search term is still there.

## UI/UX

Design: [Parts List Sorting - Design Canvas](https://claude.ai/artifact/UMNdojKWhYhRyJrjdgZa4P)

## PRD

[Parts Alphabetical Sort: Categories & Pricing - Product Requirements](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/578781186/Settings+Pricing+And+Categories+Sorting)

**Comment 78104, Vladimir Tomovic, 2026-10-07T06:10:38.130-0500:** **Test cases for SV-10135** - TestRail section Founder Mode (September 2026) (§20434), run [R495](https://shopview.testrail.io/index.php?/runs/view/495). 6 case(s): 6 for automation, 0 manual. 6 case(s) are not in a run yet; they link to the case.

**Automation (6: 0 automated, 6 planned)**

* [C154736](https://shopview.testrail.io/index.php?/cases/view/154736) Pricing Matrices opens sorted by matrix name A to Z, with an up arrow - _automation planned_ - not in a run yet
* [C154737](https://shopview.testrail.io/index.php?/cases/view/154737) Clicking Matrix Category switches A to Z and Z to A, numbers in order - _automation planned_ - not in a run yet
* [C154738](https://shopview.testrail.io/index.php?/cases/view/154738) Pricing Matrices keeps its sort after a reload, a fresh open resets it - _automation planned_ - not in a run yet
* [C154739](https://shopview.testrail.io/index.php?/cases/view/154739) The Pricing matrices tab label carries a space before the count - _automation planned_ - not in a run yet
* [C154740](https://shopview.testrail.io/index.php?/cases/view/154740) The default pricing matrix is not pinned first, it sorts by its name - _automation planned_ - not in a run yet
* [C154741](https://shopview.testrail.io/index.php?/cases/view/154741) An empty Pricing Matrices list can still be sorted, no permission blocks it - _automation planned_ - not in a run yet

**Manual (0)**

* none

_"automated" = a Playwright E2E test exists (latest result shown); "automation planned" = assigned for automation, not written yet. Results are from sv9667 (PR #3369 build)._

**Comment 78693, Chris Ward, 2026-10-14T11:13:58.330-0500:** Updated this to match the PRD as of today, after Bilal's QA questions. Each Pricing tab keeps its own sort when you switch tabs, switching location keeps the sort, and a browser refresh starts it over but keeps the search. The no-matrices case can't be reached through the app, so it only gets tested where a shop like that already exists. S2-R8, S2-R8a, S2-R9, S2-N1


## SV-10136 — Parts Alphabetical Sort - Story 3 - Fixed Rules, Sortable Columns
Type Story · Status Open · Updated 2026-10-27T03:53:48.084-0500

## Summary

Make the Part number, Category and Fixed price columns on the Fixed Rules tab sortable, load every rule so the sort covers the whole list, and put one space before the tab's record count.

## Context

No column on this tab can be sorted today. The list already arrives in part number order, so what changes for that column is that the header says so and the user can reverse it. Fixed price must sort by value rather than by the text of the rendered amount, or nine dollars lands after ten.

## Requirements

* S3-R1: The Part number column header is sortable.
* S3-R2: The Category column header is sortable.
* S3-R3: The Fixed price column header is sortable.
* S3-R4: When the user clicks a sortable column header that is not currently sorted, the list sorts by that column: A to Z for Part number and Category, highest first for Fixed price (S3-R8).
* S3-R5: When the user clicks that same header again, the list re-sorts in the opposite direction.
* S3-R5a: A third click gives the same order as the first click. Every further click flips the direction again.
* S3-R6: Part number sorts alphabetically, ignores whether letters are upper case or lower case, and compares numbers inside a part number as numbers: BRK-9, then BRK-10, then BRK-100.
* S3-R7: Category sorts alphabetically, ignores whether letters are upper case or lower case, and compares numbers inside a category name as numbers.
* S3-R8: Fixed price sorts by value. Its first click puts the highest price first: that is descending order, so the arrow points down.
* S3-R9: The second click on Fixed price puts the lowest price first: ascending order, so the arrow points up.
* S3-R10: Only one column is sorted at a time.
* S3-R11: The column being sorted shows an arrow for the direction that is currently applied.
* S3-R12: The list opens sorted by Part number ascending (numeric-aware, per S3-R6), and that header shows the ascending arrow.
* S3-R12a: When the tab reloads in place, the sort the user chose stays applied and the header arrow stays where it was. Opening the page afresh returns the list to Part number ascending. Switching location on the page keeps the sort too. A browser refresh, or coming back with Back, counts as opening afresh; the search term is kept.
* S3-R12c: Switching to the Pricing Matrices tab and back keeps this tab's sort.
* S3-R12b: The tab lists only fixed rules whose part has a category, as it does today. A fixed rule whose part has no category is not listed; across every shop in production that is 3 rules. Listing them would change what the server sends, which this PRD rules out, so they are left for a separate ticket. If an empty Category value ever does reach the list, it sorts last in the Category column in both directions. Such a rule cannot be created from the screens, only through the API. Listing them, and testing the empty Category order, is SV-10403.
* S3-R13: Every fixed rule the tab lists (S3-R12b) loads when the tab opens.
* S3-R14: The sort covers every fixed rule, not only the rules already visible on screen.
* S3-R15: The tab label reads Fixed rules (N).
* S3-R16: One space separates the label text from the opening parenthesis.
* S3-R17: N is the total number of fixed rules loaded for the tab.
* S3-R18: Typing in the Fixed Rules search box filters the loaded rules to those that match the term, and shows them in the current sort. A rule matches when the term appears, ignoring case, in its Part number, Category or Fixed price as shown on screen. Clearing the box shows every rule again, still in the current sort. Today the box does nothing on this tab, because the server ignores the term; the release note says that it now works. The Pricing Matrices and Fixed Rules tabs share one search term, as they do today: a term typed on one tab filters the other too, and clearing it clears both.
* S3-R19: While the rules load, the Fixed Rules tab shows a loading indicator, and its column headers, search box and rows cannot be used until every rule has loaded.
* S3-N1: If no fixed rules exist, the three column headers still render as sortable. The table shows its standard empty state.
* S3-N2: If the user does not have the Settings - Parts permission, the user cannot open the Pricing page.

## Acceptance Criteria

- [ ] Given the Fixed Rules tab opens, then the list is in Part number order ascending and that header shows the ascending arrow.
- [ ] Given part numbers BRK-9, BRK-10 and BRK-100, when sorted ascending by Part number, then they appear in that order.
- [ ] Given the Category header is clicked, then the list sorts by category, its arrow is shown, and the Part number header shows no arrow.
- [ ] Given a fixed rule with no category, then it is not listed on this tab (S3-R12b); where it sorts is tested with SV-10403.
- [ ] Given fixed prices of $9.00 and $10.00, when the Fixed price header is clicked for the first time, then $10.00 comes first (highest price first) and the arrow points down.
- [ ] Given fixed prices of $9.00 and $10.00, when the Fixed price header is clicked a second time, then $9.00 comes first (lowest price first).
- [ ] Given a sortable header on the Fixed Rules tab has been clicked twice, when it is clicked a third time, then the list shows the same order as the first click (A to Z for Part number and Category, highest price first for Fixed price), and there is no third, unsorted state.
- [ ] Given a shop with more fixed rules than one page, then the sort covers every rule and not only the ones fetched so far.
- [ ] Given a sort is applied, when a fixed rule is created, edited or deleted, then the list reloads with that same sort and arrow still applied.
- [ ] Given the tab label is read, then it reads "Fixed rules (N)" with exactly one space before the parenthesis, where N is the number of rules loaded.
- [ ] Given a shop with no fixed rules, then the three headers still render as sortable and the standard empty state is shown.
- [ ] Given a sort is applied on this tab, when the user switches to Pricing matrices and back, then this tab's sort and arrow are unchanged.
- [ ] Given a sort is applied, when the user switches location on the page, then the same sort is still applied.
- [ ] Given a search term is typed on Fixed rules, when the user switches to Pricing matrices, then the same term filters that tab too.
- [ ] Given a sort and a search term are applied, when the browser is refreshed, then the list is back to Part number ascending and the search term is still there.

## UI/UX

Design: [Parts List Sorting - Design Canvas](https://claude.ai/artifact/UMNdojKWhYhRyJrjdgZa4P)

## PRD

[Parts Alphabetical Sort: Categories & Pricing - Product Requirements](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/578781186/Settings+Pricing+And+Categories+Sorting)

**Comment 78105, Vladimir Tomovic, 2026-10-07T06:10:44.582-0500:** **Test cases for SV-10136** - TestRail section Founder Mode (September 2026) (§20434), run [R495](https://shopview.testrail.io/index.php?/runs/view/495). 10 case(s): 9 for automation, 1 manual. 10 case(s) are not in a run yet; they link to the case.

**Automation (9: 0 automated, 9 planned)**

* [C154742](https://shopview.testrail.io/index.php?/cases/view/154742) Fixed Rules sorts by three columns, one at a time, each click flips order - _automation planned_ - not in a run yet
* [C154743](https://shopview.testrail.io/index.php?/cases/view/154743) Part number sorting puts numbers in order and ignores capitals - _automation planned_ - not in a run yet
* [C154744](https://shopview.testrail.io/index.php?/cases/view/154744) Category sorting puts numbers in order, and only rules with a category show - _automation planned_ - not in a run yet
* [C154745](https://shopview.testrail.io/index.php?/cases/view/154745) Fixed price sorts lowest first ascending and highest first descending - _automation planned_ - not in a run yet
* [C154746](https://shopview.testrail.io/index.php?/cases/view/154746) Fixed Rules opens by Part number ascending and keeps its sort after reload - _automation planned_ - not in a run yet
* [C154747](https://shopview.testrail.io/index.php?/cases/view/154747) All fixed rules load when the page opens, and the sort covers all of them - _automation planned_ - not in a run yet
* [C154748](https://shopview.testrail.io/index.php?/cases/view/154748) The Fixed rules tab label carries a space before the count - _automation planned_ - not in a run yet
* [C154749](https://shopview.testrail.io/index.php?/cases/view/154749) The Fixed Rules search now works and keeps the current sort - _automation planned_ - not in a run yet
* [C154751](https://shopview.testrail.io/index.php?/cases/view/154751) An empty Fixed Rules list can still be sorted, no permission blocks it - _automation planned_ - not in a run yet

**Manual (1)**

* [C154750](https://shopview.testrail.io/index.php?/cases/view/154750) Fixed Rules shows a loading indicator and is not usable until fully loaded - _the loading state is too brief to check reliably_ - not in a run yet

_"automated" = a Playwright E2E test exists (latest result shown); "automation planned" = assigned for automation, not written yet. Results are from sv9667 (PR #3369 build)._

**Comment 78694, Chris Ward, 2026-10-14T11:13:58.981-0500:** Updated this to match the PRD as of today, after Bilal's QA questions. Fixed price opens highest first, so the first click shows the arrow pointing down. Each tab keeps its own sort when you switch tabs, switching location keeps it, and a refresh starts it over but keeps the search. The two Pricing tabs share one search term, like today. A rule with no category can only come in through the API, so its sort position gets tested with SV-10403. S3-R8, S3-R9, S3-R12a, S3-R12b, S3-R12c, S3-R18

<custom data-type="mention" data-id="id-0">@Nemanja Djuric</custom> the engineering plan still says Fixed price sorts lowest first. Can you update it to highest first? S3-R8


## SV-10387 — Fixed Rules tab shows fixed prices without two decimals ($4.5, $1.4)
Type Bug · Status Open · Updated 2026-10-22T14:03:03.510-0500

Settings → Parts → Pricing → Fixed Rules builds the Fixed price column as `` `$${row.fixedPrice}` `` from a raw float, so production shows `$4.5`, `$16.1` and `$1.4` instead of `$4.50`, `$16.10` and `$1.40`.

**Fix:** render with the existing currency formatter (`formatCurrency` with `cents: false`, or `formatCurrencyValue(value, 2)`) through the column's `format`. Keep `field` as the raw number so sorting by value (SV-10136, S3-R8) isn't affected.

**AC:** every fixed price shows two decimals with a thousands separator, and sorting by value is unchanged.

The design canvas flagged this as "worth its own ticket". It's outside SV-10136's scope.


## SV-10394 — Verify: Categories sorting (Name, QuickBooks, pinned Default)
Type Task · Status Board Backlog · Updated 2026-10-27T03:53:48.790-0500

Post-implementation checklist for SV-10134. Tech plan: _Parts Settings Sorting_, Phases 1–2 (Milan has the current copy). PRD: [Settings "Pricing" And "Categories" Sorting](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/578781186/Settings+Pricing+And+Categories+Sorting). Covers FR-001–FR-012, FR-026 and NFR-001/002/005.

As **admin** at Settings → Parts → Categories:

* \[ \] Opens name A→Z, ↑ on Name, Uncategorized with Default badge in row 1
* \[ \] Names with numbers read naturally (Tier 9 before Tier 10), and case is ignored (alternator before Zinc)
* \[ \] Clicking Name toggles Z→A / A→Z with the arrow following; Uncategorized stays row 1
* \[ \] On a QuickBooks-connected shop, the QuickBooks column sorts A→Z then Z→A; the arrow moves and Name shows none; unmapped rows show "Parts" and sort under P
* \[ \] Edit, create or delete a category: the sort stays
* \[ \] Type a search: matches show in the current sort
* \[ \] Leave and return: back to name A→Z
* \[ \] A shop without QuickBooks has no QuickBooks column
* \[ \] Block `bookkeeping/integration` (500) on a QuickBooks-enabled workplace: exactly **one** toast, "Unable to check QuickBooks connection. Please try again."; the QuickBooks column is hidden; the page stays; Name still sorts
* \[ \] Expired sign-in during the QuickBooks check: the usual sign-out, not the QuickBooks message (S1-N5)
* \[ \] With QuickBooks sorted, click Name: Name A→Z, Uncategorized still row 1 (S1-R5a)
* \[ \] Switch location: the sort stays; with QuickBooks sorted, switching to a location without QuickBooks hides that column and returns to Name A→Z with ↑ on Name (S1-R15a)
* \[ \] Refresh the browser (or Back): back to name A→Z, search term kept
* \[ \] A large organization (1,000+ categories) loads fully in a single loading state; no partial list
* \[ \] Arrows are checked with the mouse away from the headers (hovering an unsorted sortable header fades its arrow in, by design)
* \[ \] Console clean

When all verification tickets for this feature are Done, it is ready for QA.

**Comment 78695, Chris Ward, 2026-10-14T11:13:59.467-0500:** Added checks to match the PRD as of today: Name click while QuickBooks is sorted, switching location (including the fall back to Name when the new location has no QuickBooks), browser refresh, and the expired sign-in case. S1-R5a, S1-R15a, S1-N5


## SV-10395 — Verify: Pricing Matrices sorting and tab labels
Type Task · Status Board Backlog · Updated 2026-10-27T03:53:49.123-0500

Post-implementation checklist for SV-10135. Tech plan: _Parts Settings Sorting_, Phase 3 (Milan has the current copy). PRD: [Settings "Pricing" And "Categories" Sorting](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/578781186/Settings+Pricing+And+Categories+Sorting). Covers FR-013–FR-017, FR-024 (label spacing) and FR-026.

As **admin** at Settings → Parts → Pricing, Pricing matrices tab:

- [ ] Tab labels show a space before the count, for both tabs
- [ ] Opens name A→Z with ↑ on Matrix Category; clicking toggles
- [ ] The Default matrix sits at its alphabetical position with its badge (not pinned)
- [ ] Duplicate/edit/delete columns show no arrow or hover affordance
- [ ] Create, edit, duplicate or delete a matrix: the sort stays; leave and return: A→Z
- [ ] Switching tabs and back keeps each tab's sort
- [ ] Search behaves as it does today: the two tabs share one search term, so a word typed on one tab filters the other too (S3-R18)
- [ ] Switch location: the sort stays (S2-R8)
- [ ] Refresh the browser (or Back): back to A→Z, search term kept

When all verification tickets for this feature are Done, it is ready for QA.

**Comment 78696, Chris Ward, 2026-10-14T11:14:00.228-0500:** Added checks to match the PRD as of today: switching location keeps the sort, a refresh starts it over but keeps the search, and the two tabs share one search term like they do now. S2-R8, S3-R18


## SV-10396 — Verify: Fixed Rules sorting, load-all, release note
Type Task · Status Board Backlog · Updated 2026-10-27T03:53:49.452-0500

Post-implementation checklist for SV-10136. Tech plan: _Parts Settings Sorting_, Phases 4–5 (Milan has the current copy). PRD: [Settings "Pricing" And "Categories" Sorting](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/578781186/Settings+Pricing+And+Categories+Sorting). Covers FR-018–FR-029.

As **admin** at Settings → Parts → Pricing, Fixed rules tab:

* \[ \] Opens by part number ascending, numeric-aware (10GW before 10953464), with ↑
* \[ \] Category sorts A→Z then Z→A; Fixed price sorts highest first then lowest first ($10 before $9 on the first click, with ↓; S3-R8, S3-R9); only one header has an arrow
* \[ \] Add or edit a fixed rule: the sort stays; leave and return: part number ascending
* \[ \] Switch to Pricing matrices and back: each tab keeps its own sort (S3-R12c)
* \[ \] Switch location: the sort stays (S3-R12a)
* \[ \] Refresh the browser (or Back): back to part number ascending, search term kept
* \[ \] A large shop (the 9k-rule tenant, or 2k+ seeded) shows one loading state, then the full list; the count in the tab matches
* \[ \] Search by part number, category name, or price as shown (e.g.  The search term is shared with the Pricing matrices tab, as today (S3-R18).`$4.5`): matching rows appear in the current sort; clearing brings every rule back, still sorted
* \[ \] While rules load (9k-rule tenant): loading bar shown; headers, rows and the search box don't respond; tabs and Add fixed rule still work
* \[ \] Release note written (US spelling), including that Fixed Rules search now works, and handed to whoever compiles the release

When all verification tickets for this feature are Done, it is ready for QA.

**Comment 78697, Chris Ward, 2026-10-14T11:14:00.786-0500:** Fixed this to match the PRD as of today. Fixed price opens highest first now, so the first click shows $10 before $9 with the arrow pointing down. Also added checks for switching tabs, switching location, refreshing the browser and the shared search. S3-R8, S3-R9, S3-R12a, S3-R12c, S3-R18


## SV-10403 — Parts Alphabetical Sort - Story 4 - Fixed Rules, List Rules Without A Category
Type Story · Status Open · Updated 2026-10-27T03:53:50.163-0500

### Summary

List every fixed rule on the Fixed Rules tab, including a rule whose part has no category. Today those rules are left out of the list entirely.

### Context

Raised by Milan Zivanovic during tech planning for Parts Alphabetical Sort (Confluence comment 882475016). The Fixed Rules tab only lists rules whose part has a category, so a category-less rule never appears. Across every shop in production that is 3 rules. The Parts Alphabetical Sort PRD rules out changing what the server sends, so S3-R12b records the gap and this story fixes it separately, after that release. These rules cannot be created from the screens, only through the API, so testers set one up that way (PRD v22, S3-R12b).

### Requirements

* Every fixed rule is listed on the Fixed Rules tab, whether or not its part has a category.
* A rule whose part has no category shows an empty Category cell.
* An empty Category value sorts last in the Category column, in ascending and descending order alike (the existing S3-R12b fallback).
* The tab label count N in "Fixed rules (N)" includes these rules (S3-R17).
* Fixed Rules search (S3-R18) matches these rules on Part number and Fixed price like any other rule.

### Acceptance Criteria

- [ ] Given a fixed rule whose part has no category, when the user opens the Fixed Rules tab, then the rule is listed with an empty Category cell.
- [ ] Given the Category column is sorted ascending or descending, when the list includes a rule with no category, then that rule is last.
- [ ] Given 3 category-less rules exist at a location, when the tab opens, then the label count includes all 3.

### UI/UX

No new design. The row uses the existing Fixed Rules row; the Category cell is empty.

### PRD

[Settings "Pricing" And "Categories" Sorting](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/578781186) (S3-R12b, S3-R13, S3-R17, S3-R18). Not in this release.

**Comment 78698, Chris Ward, 2026-10-14T11:14:01.501-0500:** Added a note on test setup: these rules can't be made from the screens, only through the API, so set one up that way to test this. S3-R12b


## SV-10445 — Fixed Rules tab omits fixed rules whose part has no category
Type Bug · Status Open · Updated 2026-10-22T14:03:04.121-0500

The Fixed Rules tab (Settings → Parts → Pricing) lists only fixed rules whose catalog part has a category. `DbalPartFixedPriceFetcher` inner-joins `part_category`, but `catalogue_part.category` is nullable. Production has **3** such rules across all shops, and they can't be seen or edited from the tab.

**Fix:** `leftJoin` `part_category`, returning `categoryId`/`categoryName` as null; the FE already sorts an empty Category last in both directions (S3-R12b). Add a functional test with a category-less fixed rule.

Deferred from SV-10136 by Product ("not this release").
