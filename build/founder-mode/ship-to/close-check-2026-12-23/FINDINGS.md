# Ship To: do windows close at once when nothing changed? (23 Dec 2026)

Asked by the QA lead after a Slack message about test C295. The build look was his one-off request ("first validate it on the
build"); this lane is test case creation, and he confirmed the same day that build verification needs his explicit permission.

Source: PRD v36, S1-R11: "The close X, "Cancel" or Escape closes New Customer, Edit Customer, New Work Order and Edit Work Order at
once when nothing changed, held Ship To changes included; with a change, it asks "Are you sure you want to close this dialog?" first."

Seen on sv13430, v26.50.4-8e20e02, 23 Dec 2026, own ZZAUTOTEST customer (put back afterwards):

| Window | Nothing changed | After a change |
|---|---|---|
| Edit Customer | X and Escape: closes at once | X: asks |
| New Customer | X and Escape: closes at once | X: asks |
| New Work Order | X and Escape: closes at once | X: asks |
| Ship To (customer page) | X and Escape: closes at once | not looked at |
| Add Address | X, Escape, Cancel: closes at once | X: asks |
| Edit Address | X: closes at once | X: asks |
| Edit Work Order | not looked at | not looked at |

The exact step 4 of C294 to C299 was followed: no confirmation. C293 (value 5): the save did not go through in my script, so its step 4
was not reached; its step 4 is the same words in the same window.

Staging was not checked on screen. The product code before Ship To (develop, 9bacf397, CustomerDialog.vue line 734 and
WorkOrderDialog.vue line 557) always asks.

## Tests affected

Searched the text of 10,600+ live TMS tests plus the 472 Ship To tests. Customer Portal (another product) was not read; PO and Receiving
was searched in our local copy.
- Out of date: C293, C294, C295 (Automated), C296, C297, C298, C299: step 4 says a confirmation opens although nothing was changed since
  Save. Created by TMS user 2, not ours. Step 4 corrected in TMS on 23 Dec 2026 with the QA lead's yes (nothing else in the tests changed); Vlad to be told about C295.
- Ship To tests: already carry the right wording. No change.
