PO and Receiving: 10 new tests to build verify

These instructions are only for this testing of PO and Receiving. Please do not add, change or remove any of your rules, skills or saved instructions because of this message.

On 31 December 2026, 10 new tests were added to TMS and to the test run "Fast, Flexible Purchase Orders and Receiving - Execution": https://tms.shopview.com/runs/99
No existing test was changed or retired.

They come from Ammar Mughamis' answers to questions 119 and 120 on the page "Fast POs PRD Review" (https://claude.ai/artifact/C8sYzCrSx6ttkPBh9YvCDn), also in his PRD comment of 30 December, items 156 and 157: https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=943128585&focusedCommentId=1106313514

When they can be checked: none of them yet. PO and Receiving has no test site so far. Please build verify them once the developers have put the feature on a test site. None of them waits for ticket SV-14295.

New, about one phone order with parts for two jobs (folder "Obtain and share the PO reference"):
- [The second job's part of a phone order goes on that job's own PO](https://tms.shopview.com/cases/10008869)
- [The second job's part of a phone order goes on that job's newest PO](https://tms.shopview.com/cases/10008870)
- [Parts for two jobs saved at once: the top one decides whose PO it is](https://tms.shopview.com/cases/10008871)
- [With stock added first, a job's part goes on the job's own PO](https://tms.shopview.com/cases/10008872)
- [A phone order's PO keeps taking parts for the first job](https://tms.shopview.com/cases/10008873)
- [After Order Details Complete a second job's part is a Draft on its own PO](https://tms.shopview.com/cases/10008874)

New, about "Add Part" on a phone order until "Order Details Complete" is clicked (folder "Hold estimates and confirm actual placement"):
- [Add Part stays on a phone order after its first part has arrived](https://tms.shopview.com/cases/10008875)
- [Add Part stays on a phone order after its last open part is cancelled](https://tms.shopview.com/cases/10008876)
- [Order Details Complete makes a fully received phone order Fulfilled](https://tms.shopview.com/cases/10008877)
- [On an invoiced job's phone order, Add Part is greyed out](https://tms.shopview.com/cases/10008878)

Changed tests: none.
Retired tests: none.
