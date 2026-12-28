# Chris Ward, "Sales by Technician questions" https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci, read 28 Dec 2026 20:55 UTC

All of 35 to 44 answered, nothing open. 36 has a later correction (20:39 UTC): the later text holds.

## 35 Does a work order worth less than $0.00 show its full minus amount?
choice a, saved 2026-12-28T20:30:27.935927Z

> Yes, the full minus amount: (-$17.61). ShopView raises the invoice total to $0.00, but it keeps the minus amount for the parts. Sales By Customer reads that same parts amount, so the two reports still match. S4-R18 and Scenario 4 already say this, so the PRD doesn't change.

## 36 What shows when the internet connection is lost while the report loads?
choice d, saved 2026-12-28T20:30:27.941985Z

> Yes to the same message and "Retry", above the table or under the technician. One detail on the empty table: while new figures load, the previous rows stay (S9-R7). If that load then fails, figures from the old filters must not stay beside the message, so the table is empty. If the same view was only being refreshed, the figures already on screen may stay, because they belong to that view. The PRD will say this in Story 9.

## 36 What shows when the internet connection is lost while the report loads?
choice d, saved 2026-12-28T20:39:10.434341Z

> Correction to my answer above, on the wording. Above the table: "Something went wrong loading this report. Please try again." with "Retry". Under a technician: "Something went wrong loading these lines." with "Retry", and lines already loaded stay (Story 6). If the report's load fails after a filter change, the table is empty, with no "No record matches these filters" text. If the same view was only being refreshed, its rows may stay. The PRD says this in Story 9 error handling.

## 37 Who gets the "Forgotten" tag on a shared line?
choice a, saved 2026-12-28T20:30:27.949004Z

> Only under the technician who forgot. The build is written this way. S6-R14a will say so.

## 38 Where does "(No company)" go when the lines are sorted by Customer?
choice b, saved 2026-12-28T20:35:43.953028Z

> It sorts as the text it shows: first from A to Z, last from Z to A. The bracket comes before digits and letters in the reports' name order, and Sales By Customer sorts by the shown name too. The build already works this way. S7-R21 will say that "(No company)" is not an empty value.

## 39 What does Billed Labor Rate show for a line without a labor rate?
choice a, saved 2026-12-28T20:35:43.965919Z

> The long dash, sorted last in both directions, on the screen and in the exports. This is mostly fixed-price lines, where no labor rate is picked. A line with a real $0.00 rate still shows $0.00. The build shows $0.00 for both today, so this needs a small build change that is not on the QA site yet. Please hold that check until I tell you it is there. S6-R12 will say so.

## 40 What does a link open when every location was unticked?
choice a, saved 2026-12-28T20:30:27.955699Z

> The same view: "No locations" and the empty state. The link carries the empty choice, so it doesn't fall back to the reader's own location. S5-R21 will say so.

## 41 What does Tech Hrs show for a line where Tech time was never filled in?
choice a, saved 2026-12-28T20:30:27.96267Z

> Yes, 0.00. It never falls back to the Estimated time. S4-R6 will say so.

## 42 May the CSV put a sign in front of a name that starts with =, +, - or @?
choice a, saved 2026-12-28T20:30:27.970551Z

> Yes, protect it. In the CSV, text that starts with =, +, - or @ gets an apostrophe in front, so "+1 Trucking" becomes "'+1 Trucking". Other ShopView report CSVs use the same protection. Numbers and money are not touched, so a minus amount stays as it is, and the PDF shows the name as on the screen. S8-R4 will say so.

## 43 What does a technician see on My Timesheets for a range longer than 366 days?
choice a, saved 2026-12-28T20:30:27.97768Z

> The same as the report: "Range: 367 days (max 366)", and Apply can't be clicked. Both pages use the same date panel with the same limit. Story 11 will say so.

## 44 What do other screens show for a deleted technician on a finished line?
choice b, saved 2026-12-28T20:35:43.976443Z

> Those screens stay as they are today, so a different word there is not a bug for this project. The one exception is Edit Line on a reopened line, which shows "Deleted technician" with an X (S4-E5c). Using one name on every screen can be its own task later. The PRD will say this in S4-E5c.
