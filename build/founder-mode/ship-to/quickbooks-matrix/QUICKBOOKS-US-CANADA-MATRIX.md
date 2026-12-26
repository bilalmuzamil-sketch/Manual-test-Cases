# Ship To - QuickBooks tests, Canada and US side by side (22 Dec 2026)

All in TMS since 23 Dec 2026. PRD "Ship To" (Confluence 1044676610) version 36, Story 13.

| What QuickBooks receives | PRD | Canada test | US test |
|---|---|---|---|
| Work order invoice with its Ship To | S13-R1 | C10005761 | C10007831 |
| ShopView's own tax, with a Ship To across the border | S13-R3 | C10005762 (Canadian shop, US address) | C10007837 (US shop, Canadian address) |
| Credit memo of a work order invoice | S13-R2 | C10005763 | C10007832 |
| Part sale credit | S13-R2 | C10005764 | C10007833 |
| The Ship To address stored on the credit memos (on no QuickBooks screen: developer or automated check) | S13-R2 | C10007838 | C10007839 |
| Refund of a credit | S13-R2 | C10005765 | C10007834 |
| Invoice on "This customer" | S13-N1 | C10005766 | C10007835 |
| Part sale invoice | S13-R1 | C10005770 | C10007836 |
| Automated Sales Tax, a state where the shop collects | S13-R4 | Does not exist in Canadian companies | C10005767 |
| Automated Sales Tax, a state where it does not | S13-R5 | Does not exist in Canadian companies | C10005768 |
| No QuickBooks connected | S13-N2 | C10005769 | The country cannot matter: nothing is sent |
| Failed sync goes to the Unexported report | S13-EH1 | C10005771 | The country cannot matter: the send itself fails |
| Before the release: records are not sent again | S13-N3 | C10005772 | C10007845 |
| Staging, compared with 22 Dec: "This customer" invoice | S13-N1 | C10007840 | C10007844 |
| Staging, compared with 22 Dec: credit on "This customer" | S13-R2 | C10007841 | C10007842 (part sale and its credit) |
| Staging, compared with 22 Dec: cash refund | S13-R2 | C10007843 | C10007846 |
| Credit with $0 tax and a Ship To (work order) | S13-R3 | C10008129 | C10008127 |
| Credit with $0 tax and a Ship To (part sale) | S13-R3 | Only US companies are sent the tax amount; Canada side shown by C10008129 | C10008128 |
| Part sale credit with tax and no Ship To | S13-R3, S13-N1 | Only US companies are sent the tax amount; Canada side shown by C10005764 and C10007841 | C10008130 |
