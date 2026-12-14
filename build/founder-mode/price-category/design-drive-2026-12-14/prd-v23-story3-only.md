<!-- PRD v23 with Stories 1-2 removed (parked: moved to Tiered Pricing, QA lead 14 Dec 2026); made for spec_to_design_check -->
<!-- Confluence 578781186 "Settings "Pricing" And "Categories" Sorting" lastModified Oct 14, 2026 (v23 per its change log), read 2026-12-14 via Atlassian MCP getConfluencePage markdown; body verbatim -->

**Companion Video:** <https://www.loom.com/share/262e61485be24d07984b571b3350635b> 

|  |  |
| --- | --- |
| **Epic** | [SV-11258](https://shopview.atlassian.net/browse/SV-11258) |
| **Owner** | @Chris Ward |
| **Status** | In development - 2026-09-23 |
| **Design** | <https://claude.ai/artifact/UMNdojKWhYhRyJrjdgZa4P> |

---

## 1. Business Case

The Categories and Pricing pages in Parts management do not give staff a reliable way to order what they are looking at. On Categories the Name column looks sortable and shows a sort arrow, but clicking it does not change the order of the rows. On the Pricing Matrices and Fixed Rules tabs no column can be sorted at all. Staff working through long lists have to scan every row to find one entry, which wastes time on a task that should take seconds.

---

## 2. Feature Overview

**Settings → Parts → Categories**

\- All categories load when the page opens.

\- The list opens sorted by name, A to Z.

\- The Name column can be sorted by the user.

\- The QuickBooks Products and Services column can be sorted by the user.

\- Only one column is sorted at a time.

\- The Default category stays first in the list under every sort, as it does today. Every other category sorts beneath it.

\- A sort the user applies survives a reload in place and survives a search. Opening the page afresh returns it to name, A to Z.

**Settings → Parts → Pricing → Pricing Matrices tab**

\- The list opens sorted by matrix name, A to Z.

\- The Matrix Category column can be sorted by the user.

\- The default matrix is not pinned. It sorts in the position its name gives it, as it does today.

**Settings → Parts → Pricing → Fixed Rules tab**

\- All fixed rules load when the tab opens.

\- The Part number, Category and Fixed price columns can be sorted by the user.

**How the sorts compare values**

\- Sorting ignores whether letters are upper case or lower case.

\- Sorting is numeric-aware: a number inside a value is compared as a number, so `BRK-9` comes before `BRK-10` rather than after `BRK-100`.

\- A row with no value in the sorted column sorts last, in both ascending and descending order. Of the columns this PRD makes sortable, the Category column on the Fixed Rules tab is the only one that can be genuinely empty. The Categories page's QuickBooks Products and Services column is never empty, for the reason given in S1-R17.

**Sort arrows**

\- A sortable column header shows an arrow when it is the column being sorted. The arrow points up for ascending and down for descending.

\- At rest, only the column being sorted shows an arrow. Hovering any other sortable header shows a faint arrow as a hint, as every ShopView table does today.

\- Each click on the header being sorted flips its direction. A third click gives the same order as the first click. No click clears the sort or returns the list to its opening order.

\- A column that cannot be sorted shows no arrow and gives no hover affordance.

**Tab labels**

\- Both tab labels have one space before the record count: `Pricing matrices (N)` and `Fixed rules (N)`.

> *\* Context note: The tab labels are written in sentence case. The design system may display them in capitals. That is expected and is not a defect.*

**Out of scope**

\- Sorting by any column not named in this PRD.

\- Sorting Fixed Rules on the server.

\- Any change to how much data is loaded, beyond what these sorts need in order to work.

\- Any change to the search boxes on Categories and Pricing Matrices. Search there keeps working exactly as it does today. The Fixed Rules search box is the one exception: today it does nothing, and this PRD makes it work (S3-R18).

---

## 3. Jobs to be Done / Goals

**When** I am looking for one category in a long list, **I want to** put the list in alphabetical order, **so I can** find it without reading every row.

**When** I am checking which pricing matrices exist, **I want to** order them by name, **so I can** confirm at a glance whether the one I need is set up.

**When** I am reviewing fixed price rules, **I want to** order them by part number, category or price, **so I can** spot the rule I need or find prices that look wrong.

**Goals**

\- Make every sort control on these three surfaces do what it appears to do.

\- Give every list a predictable starting order.

\- Reduce the time it takes to find one row in a long list.

---

## 4. Key Decisions

\- **Categories loads all of its records at once.** Every category loads when the page opens, so sorting covers the whole list and needs no further trips to the server.

> *\* Context note: Today the page loads a portion of the list and fetches more as the user scrolls. Sorting only the part that has loaded would put rows in the wrong order, so the full list has to be present before a sort can be trusted.*

\- **Fixed Rules loads all of its records at once.** Every fixed rule loads when the tab opens, for the same reason.

> *\* Context note: This matches how the Pricing Matrices tab already behaves.*

\- **The Default category stays pinned to the top of the Categories list, and the default pricing matrix stays unpinned.** Both are the behavior that is live in production today, and neither changes. In Categories, the Default row is first under every sort and in both directions, and the rest of the list sorts beneath it. In Pricing Matrices, the default matrix carries its Default badge and takes whatever position its name gives it. The two lists therefore behave differently from one another, deliberately. **Rejected:** unpinning the Default category so that the two lists match and the list is purely alphabetical. That reads tidier, but it is a behavior change to a list every shop uses daily, and it is not what this feature was asked to do.

\- **Sorting is numeric-aware.** A value containing a number compares by that number, so a numbered series reads the way a person counts it: `BRK-9`, `BRK-10`, `BRK-100`. **Rejected:** a plain character comparison, which is technically "alphabetical" and puts `BRK-100` ahead of `BRK-9`. Someone hunting a part number is hunting a number, and the plain comparison reads as broken.

\- **A header toggles; there is no third state.** The first click sorts the column, the second reverses it, and the third gives the first click's order again. Opening the page afresh is how a list returns to its opening order. This is the same rule as every other table in ShopView (Default Sorting, decided 2026-10-13). **Rejected:** a third click that returns the list to its opening order, which makes the same click do two different things.

\- **Fixed price opens on the highest price.** Its first click puts the highest price first, like every money column in ShopView (Default Sorting, decided 2026-10-06). **Rejected:** lowest first, which would make this the one money column in ShopView that opens the other way.

\- **Empty values sort last, whichever direction the sort runs.** A fixed rule can exist without a category. The Fixed Rules tab does not list those rules today and this PRD does not change that (S3-R12b), but the sort still treats an empty Category value as last so the rule holds if one ever reaches the list. **Rejected:** treating empty as the lowest value, which is what a bare comparison does and which buries the rules that carry a category under the ones that do not when a shop sorts that column ascending.

\- **The Categories page's QuickBooks Products and Services column is left exactly as it reads today, and the empty-value rule does not apply to it.** A category that has never been mapped shows the word Parts in that column rather than an empty cell, which is what the page has always done, so there is no empty state there for a rule to act on and unmapped categories sort under P alongside any mapping named Parts. **Rejected:** two alternatives. Showing the cell empty so the empty-value rule could apply would change what every shop sees on a page nobody asked us to change. Keeping the word on screen while sorting those rows to the bottom would make the list read as out of alphabetical order, which is the complaint this feature exists to fix.

> *\* Context note: this was found during the technical-specification readiness pass on 2026-09-15. The earlier wording of S1-R17 described an empty cell that the page never shows, which QA could not have tested. @chris ruling, 2026-09-15: leave production alone.*

\- **A sort belongs to the user until they leave the page.** Creating, editing or deleting a row reloads the list in place and the sort stays as the user set it; so does typing a search term, which refetches the matching rows and presents them in that same order. Only opening the page afresh returns it to the default. **Rejected:** resetting on every reload, which made a parts manager who is mapping twelve categories re-apply their sort twelve times.

\- **One habit changes on release day, so the release notes say so.** A user who is used to a sort clearing itself after an edit will find it still applied. It is an improvement and it is not discoverable by looking, so the release notes name it. **Rejected:** shipping silently, on the grounds that a better sort needs no announcement; the person who notices first is the one who had learned the old behavior.

> *\* Context note: today both a reload in place and a new search term clear the sort. Keeping it through each of them is the one part of this feature that is more than making a header work.*

---

## 5. Terminology

\- **Reload in place** - the list refetches while the user stays on the page. Creating, editing or deleting a row does this when its dialog closes, and so does typing a new search term. The user's sort survives it.

\- **Fresh open** - the user arrives at the page again, having been somewhere else. Each list returns to its own default sort. A browser refresh, or coming back with Back, also counts as a fresh open; the search term is kept, as it is today.

\- **Tab switch** - moving between Pricing Matrices and Fixed Rules while staying on the page. It is neither a reload in place nor a fresh open: each tab keeps its own sort.

\- **Default category** - the category row named "Uncategorized", which carries the "Default" badge and cannot be edited.

\- **Fixed rule** - one inventory part that has a fixed selling price set. The Fixed Rules tab lists those parts, so the list grows with the parts catalog rather than with the number of categories.

---

## 6. Assumptions

\- All three lists are small enough to hold in the browser. Production figures: the largest organization has 1,076 categories (the next largest have 270 and 249). The fixed-rule list is larger, since a rule exists per part rather than per category, and it is the only one of the three that grows with the size of the parts catalog: it peaks at 8,994 rules in one shop (the next largest have 3,053 and 2,689). At that size the Fixed Rules tab takes a few seconds to load before it can be sorted, which is why S3-R19 exists.

\- QA tests every list at these sizes, on the largest organization, and not only on a small shop.

---

## Presentation Only

Nothing in this PRD changes what the server sends. Every rule here is about the order rows are shown in and which header carries an arrow, decided in the browser from records the page has already loaded. There is no new endpoint, no new parameter, and no server behavior for QA to test: the tests are all "put the list in this state and read the order".

One consequence of that is worth stating plainly, because it is the easiest thing to break. The Categories list arrives from the server with the Default category already first. Once the browser sorts the rows it has been given, that position is no longer guaranteed by the order they arrived in, so the pin has to be kept deliberately, by the rule in S1-R19. A sort written as a plain comparison over all rows will silently move the Default category out of first place, and the list will look correct while no longer matching production.

---

## Form Factor

Desktop only, by rule. All three lists are settings pages under Settings -\> Parts. Mobile is not applicable and no mobile design pass is owed.

---

## 8. Requirements

---

### Story 3: Fixed Rules, sortable columns

**As a** parts admin, **I want** to sort the fixed rules by part number, category or fixed price, **so that** I can find a rule or review prices quickly.

**Design:** [Design canvas](https://claude.ai/artifact/UMNdojKWhYhRyJrjdgZa4P) - artboard "Fixed rules - before and after" on the first page, and "The three rules that bite" on the second. No new screen or control.

**Jira:** [SV-10136](https://shopview.atlassian.net/browse/SV-10136)

**Prerequisites:**

\- The user is on Settings → Parts → Pricing → Fixed Rules tab.

\- The user must have the **Settings - Parts** permission, which is how it reads on the permissions screen.

**Requirements:**

\- **S3-R1:** The Part number column header is sortable.

\- **S3-R2:** The Category column header is sortable.

\- **S3-R3:** The Fixed price column header is sortable.

\- **S3-R4:** When the user clicks a sortable column header that is not currently sorted, the list sorts by that column: A to Z for Part number and Category, highest first for Fixed price (S3-R8).

\- **S3-R5:** When the user clicks that same header again, the list re-sorts in the opposite direction.

\- **S3-R5a:** A third click gives the same order as the first click. Every further click flips the direction again.

\- **S3-R6:** Part number sorts alphabetically, ignores whether letters are upper case or lower case, and compares numbers inside a part number as numbers: `BRK-9`, then `BRK-10`, then `BRK-100`.

\- **S3-R7:** Category sorts alphabetically, ignores whether letters are upper case or lower case, and compares numbers inside a category name as numbers.

\- **S3-R8:** Fixed price sorts by value. Its first click puts the highest price first: that is descending order, so the arrow points down.

\- **S3-R9:** The second click on Fixed price puts the lowest price first: ascending order, so the arrow points up.

\- **S3-R10:** Only one column is sorted at a time.

\- **S3-R11:** The column being sorted shows an arrow for the direction that is currently applied.

\- **S3-R12:** The list opens sorted by Part number ascending (numeric-aware, per S3-R6), and that header shows the ascending arrow.

\- **S3-R12a:** When the tab reloads in place, the sort the user chose stays applied and the header arrow stays where it was. Opening the page afresh returns the list to Part number ascending. Switching location on the page keeps it too.

\- **S3-R12c:** Switching to the Pricing Matrices tab and back keeps this tab's sort.

\- **S3-R12b:** The tab lists only fixed rules whose part has a category, as it does today. A fixed rule whose part has no category is not listed; across every shop in production that is 3 rules. Listing them would change what the server sends, which this PRD rules out, so they are left for a separate ticket. If an empty Category value ever does reach the list, it sorts last in the Category column in both directions. Such a rule cannot be created from the screens, only through the API. Listing them, and testing the empty Category order, is SV-10403.

\- **S3-R13:** Every fixed rule the tab lists (S3-R12b) loads when the tab opens.

\- **S3-R14:** The sort covers every fixed rule, not only the rules already visible on screen.

\- **S3-R15:** The tab label reads `Fixed rules (N)`.

\- **S3-R16:** One space separates the label text from the opening parenthesis.

\- **S3-R17:** N is the total number of fixed rules loaded for the tab.

\- **S3-R18:** Typing in the Fixed Rules search box filters the loaded rules to those that match the term, and shows them in the current sort. A rule matches when the term appears, ignoring case, in its Part number, Category or Fixed price as shown on screen. Clearing the box shows every rule again, still in the current sort. Today the box does nothing on this tab, because the server ignores the term; the release note says that it now works. The Pricing Matrices and Fixed Rules tabs share one search term, as they do today: a term typed on one tab filters the other too, and clearing it clears both.

\- **S3-R19:** While the rules load, the Fixed Rules tab shows a loading indicator, and its column headers, search box and rows cannot be used until every rule has loaded.

**Negative cases:**

\- **S3-N1:** If no fixed rules exist, the three column headers still render as sortable. The table shows its standard empty state.

\- **S3-N2:** If the user does not have the **Settings - Parts** permission, the user cannot open the Pricing page.

---

## 10. Change Log

| Date | Reporter | Change |
| --- | --- | --- |
| 2026-09-23 | Chris Ward | Development started after Milan's tech review, answered on 2026-09-23. Baseline: the PRD as of v19. |
| 2026-10-13 | Chris Ward | Epic row points to SV-11258. v20. |
| 2026-10-13 | Chris Ward | A header click toggles the order, and a third click returns to the first order. Fixed price opens highest first (S3-R8). The Default category is named "Uncategorized". v21. |
| 2026-10-14 | Chris Ward | S3-R8 and S3-R9 name the order and arrow (highest first is descending, arrow down). Arrow rule: a faint hover hint on other sortable headers. Terminology: a browser refresh or Back is a fresh open (search kept); a tab switch keeps each tab's sort. New S1-R5a (Name click while another column is sorted gives A to Z), S1-R15a (a location switch keeps the sort; QuickBooks sort falls back to Name when the new location has no connection), S2-R8a and S3-R12c (each tab keeps its sort). S2-R8 and S3-R12a: a location switch keeps the sort. S3-R18: one shared search term. S1-N5: expired sign-in and no-access are not failed checks. S1-N2, S2-N1: not reachable through the app. S3-R12b: such rules come only through the API; SV-10403. v22. Bilal's QA questions. |
| 2026-10-14 | Chris Ward | Status row uses the standard stage wording (In development - 2026-09-23). No requirement changed. |
