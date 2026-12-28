# Ship To — PRD validation answer ledger (Rule 156)

Page: https://claude.ai/artifact/D96vmL5PwxUjYoHpeFc8CP (PRD Review session sheet "Ship To PRD review: decisions for Product"), revision 14 read 22 Dec 2026. Answers by Chris Ward (PO), answers recorded for PRD v29/v30. Made 22 Dec 2026.

| Question | PRD | Answer (verbatim start) | Kind | Cases (https://tms.shopview.com/cases/<id>) | Status |
|---|---|---|---|---|---|
| Q1 | S9-R8 | Neither (a) nor (b) exactly ... Added as S9-R8. Needs a build change. | decision | 10006535, 10006536, 10006537 | CASED |
| Q2 | S9-N2 | (a). Any customer whose own tax charges nothing stays tax-free ... Updated in S9-N2 and S9-R3. Needs a build change. (reworded in PRD v33: k | decision | 10005704, 10006533, 10006534, N1 (draft 22 Dec), N2 (draft 22 Dec) | CASED |
| Q3 | S9-E1 | (a). Only open documents block deleting the tax. Updated in S9-E1. No build change. | decision | 10005710, 10006538 | CASED |
| Q4 | S8-R5 | (a). It goes back to the usual tax quietly. Added to S8-R5. No build change. | keep-today (quiet fallback, as for defaults) | 10006539 | CASED |
| Q5 | S12-R3 | (a). One entry for the whole change is right. Added to S12-R3. No build change. | decision | 10006543, 10006544, 10005752, 10005842, 10005918 | CASED |
| Q6 | S11-R9 | (a), with one difference from invoices ... still print it when it only matches the Bill To ... Needs a build change. | decision | 10006540, 10006541, 10005743, 10005865 | CASED |
| Q7 | S8-R5 | (a). The new job gets the Ship To's tax. A tax picked by hand stays on its own job and is not copied, as today. | keep-today (hand-picked tax not copied) | 10006560 | CASED |
| Q8 | S12-R4 | (a). Right after Customer, in the export too ... the release notes say so. No build change. | decision | 10005758 | CASED |
| Q9 | S12-R4 | (b). Not in this release. Search still finds invoice number and customer name only. | keep-today (search unchanged) | 10006561 | CASED |
| Q10 | S13-R3, S13-R4, Release day | Taken back by the PRD Review session, 22 Dec 2026 (page LBx2vbYk8jbWT5DFmtd8EK): the claim was wrong, a part sale credit already sends ShopView's tax. No answer needed | withdrawn | - | CLOSED, no case |
| Q11 | S7-R10 | Taken back by the PRD Review session, 22 Dec 2026 (same page): the build follows S7-R10. No answer needed | withdrawn | 10005891 (unchanged) | CLOSED |
| Q12 | S8-R5, S9-E1, Reverse | A. "Go back to the usual tax quietly, same as Q4 for split and reopen. Added to S8-R5 (PRD v34). No build change." (Chris Ward, 22 Dec 2026) | keep-today (quiet fallback) | C10007819 | CASED 23 Dec 2026 |
| Q13 | S3-N3, S5-R10, S6-N1 | A. Compare Address 2 too, so both suites can be saved. Small build change for Dipesh. (Chris Ward, 23 Dec 2026) | decision | 10007889, 10007890, 10007891, 10007892, 10007893 | CASED 23 Dec 2026 |
| Q15 | S13-R4 | A. S13-R4 rewritten with the suggested wording; nothing to build. (Chris Ward, 23 Dec 2026) | decision | 10005767, 10007835, 10007902 | CASED 23 Dec 2026 |
| Q16 | Release day | A. "Cancel" removed from the Release day line. No build change. (Chris Ward, 23 Dec 2026) | decision | 10005540, 10005542, 10005544 | CASED |
| Q18 | S4-R3 | A. The gray line hides only while it names the tax picked now, in Add Address and Edit Address. PRD v38. (Chris Ward, 23 Dec 2026) | decision | 10007913, 10007914, 10007915, 10007895 | CASED |
| Q19 | State by action table, S8-N2 | A. Change Customer on an Invoiced document: not available, reverse the invoice first. PRD v38. (Chris Ward, 23 Dec 2026) | decision | 10005699, 10007904 | CASED |
| Q20 | S7-R10 | A. The same merge rule applies when the user picks "Add To Customer". PRD v38, no build change. (Chris Ward, 23 Dec 2026) | keep-today | 10007908, 10007909 | CASED |
| Q21 | Terminology, S5-N3, S5-E2, S8-N2, S9-E1, S10-R2, S11-R7, M1 | A. Same as an invoiced job: locked until reopened, prints, not touched by "Update All", does not block deleting its tax. Closed job gets its own message (SV-15114). PRD v43. (Chris Ward, 28 Dec 2026) | keep-today, plus one wording change | proposed: A1-A10, B11-B13 | WAITING FOR THE QA LEAD |
| Q22 | S3-R17, S3-R18 | B. Use the typed address: no question in the customer and asset windows, nor when editing a saved address from a document (SV-15114). PRD v43. (Chris Ward, 28 Dec 2026) | decision | proposed: A11-A14, B1-B10, B14; 10005583, 10005584, 10005884, 10005822 replaced later | WAITING FOR THE QA LEAD |
| Q23 | S6-R1, S4-R2, S4-R3, S5-R4, S3-N3, S11-R5, S11-R9, S12-R1 | A. All seven as built. PRD v43, no build change. (Chris Ward, 28 Dec 2026) | keep-today | 10005627, 10005628, 10007918, 10005730, 10005753; proposed: A15-A24 | WAITING FOR THE QA LEAD |
| Stays-same row 2 | S9-R8 | Kept, by your answer in S9-R8. | keep-today | 10006535 | CASED |
| Stays-same row 8 | S1-R11 | Changes as S1-R11 says. | decision | 10005540, 10005541, 10005542, 10005543, 10005544, 10005545 | CASED |
| Stays-same row 9 | S3-R12 | Changes as S3-R12 says. | decision | 10005791, 10005792, 10005793, 10005794, 10005795, 10005796 | CASED |
| Stays-same row 13 | S9-N2 | Same as today, as S9-N2 says since v33. | keep-today (taxable fee taxed at the customer's own tax) | N1 (draft 22 Dec), N2 (draft 22 Dec) | CASED |


**22 Dec 2026, afternoon:** newer copy of the review page read: https://claude.ai/artifact/LBx2vbYk8jbWT5DFmtd8EK (raw copy in answers-34-39-2026-12-22/prd-review/). Its ten PRD wording fixes are all in PRD v35: S1-R7/S1-R11 no Cancel (C10005540, C10005542, C10005544 change), S9-N2 wording (cases unchanged), S15-R2 Public API customer change (C10007824), S11-N2 credit compared with Credit To (C10007822, C10007823), S5-E3/E4/E5 and S11-R9 while a change saves (six timing cases change).

## 28 Dec 2026: "Ship To PRD Review" questions 21, 22, 23 (Chris Ward, saved 13:34:38 UTC; PRD v43)
| Question | Answer | Tests |
|---|---|---|
| 21 closed No Charge / Internal work order | A | new 10008370 to 10008379; the new closed message waits for SV-15114 (list B) |
| 22 the customer's own address question | B | new 10008380 to 10008383 for the part that stays; the assets and customer part waits for SV-15114 (list B; replaces 10005583, 10005584, 10005884, 10005822 then) |
| 23 the seven points | A | new 10008384 to 10008393 |
