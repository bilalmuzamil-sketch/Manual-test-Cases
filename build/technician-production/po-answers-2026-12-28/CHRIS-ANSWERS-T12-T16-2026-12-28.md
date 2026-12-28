# Chris Ward, 28 Dec 2026, 14:52:22 UTC: wording points T12 to T16 on "Technician Production PRD Review" (https://claude.ai/artifact/TknEYSoJJ6o5N7LdQKwFVd)

Read 28 Dec 2026 about 15:36 UTC. All five: choice A ("OK, fix it"). Notes word for word:
| Point | Note | What PRD v43 says now | Tests |
|---|---|---|---|
| T12, a download made after the data changed | "Done in PRD version 43." | S8-R3: the export has the newer rows and figures, the screen shows them once it loads fresh data | no live test: one new |
| T13, a clock past midnight | "Already in the PRD." | S11-R5, S11-R5a unchanged | none |
| T14, technician deleted before the release who was only on the line from the Schedule | "Done in PRD version 43." | S4-E5b: "If only the deleted technician is still recorded on the line, it goes to "Deleted technician"; if nobody is, it goes to Unassigned." | one new, on staging; the record must be made before staging gets the feature. 10008165 to 10008168 stay right: their lines were assigned as in Edit Line (make2, make3, make4.mjs), so the deleted technician is still recorded |
| T15, "they change no work order" | "Done in PRD version 43." | section 1 names the delete effect | none (10008155 to 10008157, 10008394, 10008395 cover it) |
| T16, Unassigned and Deleted technician in the narrowed filter | "Done in PRD version 43." | S5-E1: "Unassigned and Deleted technician follow the same rule." | no live test: two new |

PRD v43 also has the text for questions 13 (S4-E5c) and 14 (S11-N5 and the message). QA site still v26.52.3-bf6f0e9: the build changes for 13 and 14 and the removal of the switch are not there yet.
