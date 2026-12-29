# Technician Production: Chris Ward, question 45 on "Sales by Technician questions" (https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci), answered 29 Dec 2026, 15:54 UTC

Choice: a. "Yes. Being on the line from the Schedule counts the same, so Ana cannot be deleted, only deactivated."
Note, word for word: "Yes. A shift on the Schedule puts the technician on the line, the same as picking them in Edit Line, so Ana can't be deleted, only deactivated. If removing the shift takes Ana off the line, it no longer counts. The PRD now says this in S4-E5. The new block is not on the QA site yet."
Slack DM, 15:55 UTC (ts 1798559748.460179): the same, "I answered question 45 on your page and updated the PRD (version 46, S4-E5)."

| Point | Test |
|---|---|
| A shift counts as picked in Edit Line | new S4-79 (draft) |
| Only deactivated, not deleted | new S4-79 (draft): Deactivate Account can be clicked |
| Shift removed and off the line: no longer counts | new S4-80 (draft) |
| The other side: only an unfinished line from the Schedule does not block (S4-E5, S4-E5a) | new S4-81 (draft) |
| Not on the QA site yet | all three go to "On hold - waiting for the developer" |

PRD v45 to v46: only the sentence "Being on the line from a shift on the Schedule counts the same as being picked in Edit Line." in S4-E5. Tech plan v12 to v13: the same sentence (FR-069) and the version numbers. No live test contradicts it: 10008403 and 10008666 are about a technician deleted before the release (S4-E5b).
