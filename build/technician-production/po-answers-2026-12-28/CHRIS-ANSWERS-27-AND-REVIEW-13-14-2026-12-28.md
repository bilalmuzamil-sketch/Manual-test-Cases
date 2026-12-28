# Chris Ward, 28 Dec 2026: question 27 and PRD Review questions 13 and 14

Read 28 Dec 2026 about 14:36 UTC. Answers copied word for word.

## "Sales by Technician questions" question 27 (https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci): Will every shop have the report on release day, now that it has an on/off switch?
Saved 2026-12-28T14:29:13.700807Z, choice "d"

> Yes, every shop has the report from release day, new shops too, and there is no switch at all. The switch was a feature flag Nikola added as a safety measure, so the report could be turned off for one shop if it ran into trouble. We don't need it: Nikola is removing it. The PRD already says "no feature flag", so it stays as written. Please hold the test "Every shop has the report with no setting to turn on" until the version without the flag is on the QA site.

## "Technician Production PRD Review" question 13 (https://claude.ai/artifact/TknEYSoJJ6o5N7LdQKwFVd): Who gets a line that is reopened after its technician was deleted?
Saved 2026-12-28T14:27:20.905489Z, choice "none, note only"

> Neither A nor B: the deleted technician keeps their share until a manager takes them off. Reopening the line changes nothing by itself, so a line reopened by mistake and completed again keeps the same credit. On a reopened line, Edit Line shows "Deleted technician" with an X. When a manager clicks the X and saves, that technician comes off the line and off the report. In your example, Carl gets all 3.00 hours; with nobody left on the line, it goes to Unassigned. If the manager adds Carl but leaves the deleted technician on, they share it evenly. Clocked time is not affected. This needs a small build change from Nikola and does not hold the release. The PRD is being updated to match.

## Same page, question 14: What should the technician see when too many cards load at once?
Saved 2026-12-28T14:29:13.965434Z, choice "A"

> Show "Too many production hours are loading at once. Please try again in a moment." in the card, only after its own three tries are refused at the limit. Clocked Hours still shows. Any other failure keeps the general message. Small build change for Nikola; it does not hold the release. The PRD is being updated with the limit and the message.

Still open on the PRD Review page: wording points T12 to T16. The PRD was still version 42 at this read; Chris says it is being updated for 13 and 14.
