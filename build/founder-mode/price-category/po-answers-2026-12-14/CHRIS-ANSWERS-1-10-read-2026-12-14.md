<!-- Verbatim copy of Google Doc 1ThKHNqZBx3yFwEA4Q1fN9tabaB3Uj0TGGv7yStJ1WRI ("Pricing and Categories sorting – questions for Chris Ward (14 Oct 2026)"), read 2026-12-14 via Drive. Answers by Chris Ward. -->

# **Pricing and Categories sorting – a few questions for Chris Ward**
Dear Sir,
We have updated all the Pricing and Categories sorting test cases to your page as you edited it on 14 October: the Fixed price column now opens on the highest price, and every further click flips the order. We also used the design, the stories and the engineering plan.
While doing that, we found a few points your page doesn't settle. In most of them, the engineering plan or a Jira ticket says one thing and your page says nothing. Each one decides what a tester should mark as pass or fail. Could you please write your answer under each question? A short answer is perfect.
Page: [Settings "Pricing" And "Categories" Sorting](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/578781186/Settings+Pricing+And+Categories+Sorting). The codes in brackets point to the line in your page.
## **1. The arrow after the first Fixed price click**
**What the page says:** the arrow points up for ascending and down for descending. The first click on Fixed price puts the highest price first (S3-R8).
**Question:** after that first click, should the arrow point down? Our cases expect down, because highest first is the descending order.
**Answer: 1. Yes, down. Highest first is the descending order, and the arrow always shows the order applied (S3-R8, S3-R9).**
## **2. An arrow when hovering a column that isn't sorted**
**What the page says:** only the column being sorted shows an arrow. A column that cannot be sorted gives no hover effect.
**What Jira (SV-10394) and the engineering plan say:** hovering a sortable column that isn't sorted makes a faint arrow appear.
**Question:** is that faint arrow on hover expected?
**Answer: 2. Yes. At rest only the sorted column shows an arrow. Hovering any other sortable header shows a faint arrow as a hint, as every ShopView table does today. A column that can't be sorted shows nothing on hover.**
## **3. Switching between the Pricing matrices and Fixed rules tabs**
**What the page says:** nothing about switching tabs. It defines only "reload in place" (the sort is kept) and "fresh open" (the sort resets).
**What Jira (SV-10395) and the engineering plan say:** each tab keeps its own sort when you switch back and forth.
**Question:** is that right?
**Answer: 3. Yes. Each tab keeps its own sort while you stay on the page; switching tabs is neither a reload nor a fresh open. Leaving the page and coming back resets both (S2-R8a, S3-R12c).**
## **4. Switching location**
**What the engineering plan says:** switching location while on the page keeps the sort. But if the QuickBooks column is sorted and the new location has no QuickBooks connection, the list goes back to Name, A to Z.
**Question:** is that what you expect?
**Answer: 4. Yes. A location switch keeps the sort, the same as a reload in place. If the QuickBooks column was sorted and the new location has no QuickBooks connection, the column disappears and the list goes back to Name, A to Z, with the arrow on Name (S1-R15a).**
## **5. Refreshing the browser**
**What the page says:** a fresh open is arriving at the page again, having been somewhere else.
**What the engineering plan says:** a browser refresh (or going back) also resets the sort, but keeps what was typed in the search box.
**Question:** should a browser refresh reset the sort?
**Answer: 5. Yes. A browser refresh, or coming back with Back, counts as a fresh open: the sort resets to the default. The search term stays, as it does today.**
## **6. One search box for both Pricing tabs**
**What the page says:** search on Pricing matrices keeps working exactly as it does today, and search on Fixed rules now works (S3-R18).
**What the engineering plan says:** the two tabs share one search term, so a word typed on Fixed rules also filters Pricing matrices, and the other way round.
**Question:** is the shared search term fine?
**Answer: 6. Yes. The two tabs share one search term, as they do today: a word typed on one tab filters the other too, and clearing it clears both (S3-R18).**
## **7. When the QuickBooks check fails**
**What the page says:** the user is told once, "Unable to check QuickBooks connection. Please try again.", and that is the only message for the failure (S1-N5).
**What the engineering plan says:** some failures, such as an expired sign-in, may still show their own message as well.
**Question:** should every kind of failure show only that one message?
**Answer: 7. Yes, only that one message, shown once. An expired sign-in, or a user without access to integrations, is not a failed check: the app's usual sign-out or permission handling applies, and this message does not show (S1-N5).**
## **8. Clicking Name while the QuickBooks column is sorted**
**What the page says:** what a Name click does while Name is sorted (S1-R5, S1-R6), but not when another column is sorted.
**Question:** if the QuickBooks column is sorted and the user clicks Name, should Name sort A to Z?
**Answer: 8. Yes. Clicking a header that isn't the sorted column applies that column's first-click order, so Name gives A to Z, with the Default category still first (S1-R5a).**
## **9. A shop with no categories or no pricing matrices**
**What the page says:** with no categories, the Name header still shows as sortable with its arrow (S1-N2); the same for no pricing matrices (S2-N1).
**Question:** can a shop actually have no categories, given the Default category always exists, or no pricing matrices? If not, we will test these only where such a shop already exists.
**Answer: 9. No, not through the app. The Default category can't be deleted, and the default matrix can't be deleted from the screen. Test S1-N2 and S2-N1 only where such a shop already exists; otherwise mark them not testable.**
## **10. A fixed rule with no category**
**What the page says:** such rules are not listed (S3-R12b), but if one ever reaches the list, an empty Category sorts last.
**Question:** can a user create a fixed rule with no category after the release? The screens don't let us save a part without a category, so we can't create one to test.
**Answer: 10. Not from the screens, only through the API. This release doesn't list those rules (S3-R12b), so there's nothing to test on screen. The empty-Category order gets tested with SV-10403.**
## **Just for your information**
The verification ticket SV-10396 and the engineering plan (13 October) still say Fixed price sorts lowest first on the first click. Our test cases follow your page: highest first.
The page's Key Decisions cite a ShopView-wide "Default Sorting" decision. We couldn't find it in Confluence, Jira or Slack. Your page spells out both rules, so we followed the page.
Thank you very much, Sir.
Bilal Muzamil  
  
FYI (SV-10396): right, the PRD wins: highest first. SV-10396 and the other in-flight tickets are being updated to match, and Nemanja is asked to update the engineering plan.
FYI (Default Sorting): correct, the app-wide Default Sorting PRD isn't published yet. This page states both rules in full, so test against it.
