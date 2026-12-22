# Ship To - QuickBooks tests, Canada and US side by side (22 Dec 2026)

Keys V35-... are drafts waiting for the QA lead's yes; their C-ids replace them after the TMS write. PRD "Ship To" (Confluence 1044676610) version 36, Story 13.

| What QuickBooks receives | PRD | Canada test | US test |
|---|---|---|---|
| Work order invoice with its Ship To | S13-R1 | C10005761 | V35-US1 |
| ShopView's own tax, with a Ship To across the border | S13-R3 | C10005762 (Canadian shop, US address) | V35-US7 (US shop, Canadian address) |
| Credit memo of a work order invoice | S13-R2 | C10005763 | V35-US2 |
| Part sale credit | S13-R2 | C10005764 | V35-US3 |
| The Ship To address stored on the credit memos (on no QuickBooks screen: developer or automated check) | S13-R2 | V35-16 | V35-17 |
| Refund of a credit | S13-R2 | C10005765 | V35-US4 |
| Invoice on "This customer" | S13-N1 | C10005766 | V35-US5 |
| Part sale invoice | S13-R1 | C10005770 | V35-US6 |
| Automated Sales Tax, a state where the shop collects | S13-R4 | Does not exist in Canadian companies | C10005767 |
| Automated Sales Tax, a state where it does not | S13-R5 | Does not exist in Canadian companies | C10005768 |
| No QuickBooks connected | S13-N2 | C10005769 | The country cannot matter: nothing is sent |
| Failed sync goes to the Unexported report | S13-EH1 | C10005771 | The country cannot matter: the send itself fails |
| Before the release: records are not sent again | S13-N3 | C10005772 | V35-ST6 |
| Staging, compared with 22 Dec: "This customer" invoice | S13-N1 | V35-ST1 | V35-ST5 |
| Staging, compared with 22 Dec: credit on "This customer" | S13-R2 | V35-ST2 | V35-ST3 (part sale and its credit) |
| Staging, compared with 22 Dec: cash refund | S13-R2 | V35-ST4 | V35-ST7 |
