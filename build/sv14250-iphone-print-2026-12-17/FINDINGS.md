# SV-14250 — iPhone: Print stops opening after a few invoices (replication notes)

Ticket: https://shopview.atlassian.net/browse/SV-14250 (Bug, Medium, Ready to Fix, assignee Slavcho Mitrov).
Customer: Matts Truck Repair LLC (via Intercom). Recording = ticket attachment 66205 (kept out of git: 113 MB).
Date of this work: 17 Dec 2026.

## 1. What the customer's own recording shows (observed, frame by frame)
Exhibit: `ev/SV-14250_customer-recording_annotated.png`; frame sheets in `frames/`, key frames in `ev/k/`.

- Phone: iPhone, 1170×2532 screen (iPhone 12 / 12 Pro / 13 / 13 Pro / 14 size — size only; the file carries no model or iOS version). On LTE.
- ShopView is used as a **Home Screen web app**: no Safari address bar; Print opens an in-app sheet with an X (about:blank → app.shopview.com).
- 0:06 the in-app sheet shows "Preparing preview…" → the SV-13352 print flow (open the window on the click, then load the PDF) was live on that phone.
- Invoice 1 (S-4021, INV-S-4021): PDF loads → Share → Print → **Options sheet opens** (0:12, "No Printer Selected", A4) → closed with X.
- Invoice 2 (S-4020): PDF loads → Share → Print → **Options sheet opens** (0:29, printer **Brother MFC-L3720CDW series**) → closed with X.
- Invoice 3 (S-4019, INV-S-4019): **PDF loads correctly** (0:37–0:38) → Share sheet open 0:39–0:45 with Print visible → **no Options sheet ever appears**; closed at 0:46.
- 0:47–0:56 Download icon: PDF loads again → Share sheet ("1 Link and 1 Document", blob link) → Print → **no Options sheet**.
- So ShopView produced the PDF **4 of 4** times. What stops working is the iPhone's Share → Print step, from the third document on.
- Limit: an iOS screen recording does not show taps, so "tapped Print and nothing happened" rests on the customer's words plus the Share sheet staying put with no Options sheet. Whether prints 1 and 2 were actually printed is not visible (both Options sheets were closed with X).

## 2. Live check on PRODUCTION (our test account, build v26.50.3-108db2b, 17 Dec 2026)
Account: service-advisor test user (credentials in /tmp only). Three completed work orders: S1-2016, S1-722, S1-668.
Script: scratchpad `p2.mjs` (Playwright, device preset **iPhone 12 Pro**). Logs: `live-chromium/log.json`, `live-webkit/log.json`, `live-webkit/popup-events.json`.

| Engine | Print (3 invoices in a row) | Download (3 in a row) |
|---|---|---|
| Chromium, iPhone 12 Pro preset | 3/3: window opens with "Preparing preview…", then the PDF blob loads (~2–4 s) | 3/3 real PDFs (`%PDF-`, 34–36 KB) |
| WebKit (Linux), iPhone 12 Pro preset | 3/3 window opens with "Preparing preview…"; the PDF blob is handed over but Linux WebKit has no PDF viewer, so it becomes a **download** ("Frame load interrupted" + download event) | 3/3 real PDFs |

Bucket (Rule 93): the WebKit "stays on Preparing preview…" result is **explained, not a defect** — a Linux-WebKit limitation; on the customer's real iPhone the blob loaded fine.
No toast, no blocked-popup message, no error on any of the 6 prints. ShopView's side behaves the same on the 3rd invoice as on the 1st.

## 3. What this does NOT prove
- Not reproduced on a real iPhone / real iOS Safari (no iPhone available). The iOS Share sheet and AirPrint cannot be emulated in Playwright.
- The cause of the iPhone's Print step failing is **not known**. It could be iOS itself, the Home Screen web-app mode, the blob-URL document, or something ShopView does — not established.

## 4. Developer's suggested steps (Slavcho, Slack) — assessment
- Matches the customer's flow (completed WO → Finance → Print → Share → Print, 3 times). The recording already answers his two questions: it IS the Home Screen app, and the printer is a Brother MFC-L3720CDW.
- Add: also try the **Download** icon (the recording shows it failing the same way) and **Chrome on iPhone** (the ticket says both browsers).
- A printer is probably not needed to see the failure (on invoice 3 the Options sheet never opens, and that sheet appears even with "No Printer Selected") — inference.
- Without a physical iPhone: Xcode iOS Simulator (Safari → Add to Home Screen) + Xcode's Printer Simulator on a Mac, or a cloud real-device service (e.g. BrowserStack / Sauce Labs real iPhones).

## Code pointers (ShopView/shopview @ b9a5bd46)
- `app/src/utils/pdfPreview.ts` — `openPdfPreview`: `window.open('', '_blank')` on the click, "Preparing preview…", then `previewWindow.location.href = URL.createObjectURL(pdf)`, revoked after 10 min. Added by SV-13352 (commit c92e6e4463, 27 Nov 2026).
- `app/src/components/ts/billing/Invoice.vue` ~L2330 `openPreviewPdf` (Print) and ~L2342 `downloadInvoice` (Quasar `exportFile`).
