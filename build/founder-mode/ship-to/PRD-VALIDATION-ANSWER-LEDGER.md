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
| Q10 | S13-R3, S13-R4, Release day | (not answered) | pending | - | PENDING |
| Q11 | S7-R10 | (not answered) | pending | 10005891 (watch) | PENDING |
| Q12 | S8-R5, S9-E1, Reverse | (not answered) | pending | - | PENDING |
| Stays-same row 2 | S9-R8 | Kept, by your answer in S9-R8. | keep-today | 10006535 | CASED |
| Stays-same row 8 | S1-R11 | Changes as S1-R11 says. | decision | 10005540, 10005541, 10005542, 10005543, 10005544, 10005545 | CASED |
| Stays-same row 9 | S3-R12 | Changes as S3-R12 says. | decision | 10005791, 10005792, 10005793, 10005794, 10005795, 10005796 | CASED |
| Stays-same row 13 | S9-N2 | Same as today, as S9-N2 says since v33. | keep-today (taxable fee taxed at the customer's own tax) | N1 (draft 22 Dec), N2 (draft 22 Dec) | CASED |
