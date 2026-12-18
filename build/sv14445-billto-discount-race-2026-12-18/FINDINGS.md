# SV-14445 — Bill To: invoice creation silently fails when the discount warning is confirmed while Bill To is saving

Ticket: https://shopview.atlassian.net/browse/SV-14445 (Bug, Medium, In Progress, assignee Dipesh Changawala, parent SV-12289 Bill To, Product Area Work Orders, no labels, no QA test plan).
Tested: **Staging** `app.staging.shopview.com`, build **v26.50.3-d33536d** (marker read at start of every run), 18 Dec 2026, admin (dev quick-login), location **US Location**.
Nothing posted to Jira.

## Result: REPRODUCED (2 of 2) — under a slow connection
| Run | Conditions | Result |
|---|---|---|
| gap-slow-5000 (S4-45635) | warning code held 3 s + Bill To save held 5 s | **Reproduced**: Continue clicked while the save was running → warning closed, **no invoice request sent, no message**; after the save: Bill To = 10 Trucking, no invoice. Retry → warning → Continue → invoice created (201). |
| gap-slow-run2-5000 (S4-45640) | same, picked "2 Trucking" | **Reproduced**: no invoice request after Continue, no message; afterwards S4-45640 has Bill To = 2 Trucking and no invoice (read back by API). |
| gap-saveonly-5000 (S4-45641) | only the Bill To save slowed | Not reproduced: the warning arrived before the Bill To list filled, so no Bill To change could be made; invoice created normally. |
| natural / gap-natural / behind-dialog / pick-then-create / keyboard | normal speed | Not reproduced — protections below held every time. |

"Held" = **COMPARISON ONLY**: the test browser delayed those two network requests to imitate a slow connection. It is not a ShopView feature and users cannot do it. No server data was changed to cause the failure.

Exhibit: `ev/SV-14445_staging-reproduction_annotated.png` (4 panels). Raw run logs + screenshots: `ev/<run>/`.

## What protects the normal-speed path (observed)
1. While Create Invoice runs its first checks, the Bill To picker is **locked** (greyed) — opening it does nothing.
2. Once the warning box is on screen, its see-through background covers the whole page — a click on the picker or on an open Bill To list lands on the background (`q-dialog__backdrop`).
3. Keyboard focus is trapped in the warning (Tab cycles Continue → Cancel only).
4. If Bill To is changed first, Create Invoice is greyed out until the save finishes (~0.3 s here).

## The gap (observed + code)
After Create Invoice, the picker **unlocks ~1.8–2.6 s later, before the warning has appeared** (timeline logged every 15 ms). On a slow connection the warning's code (loaded on first use) takes longer, so the user can open Bill To, pick a customer (save starts) and then press Continue on the warning while the save is still running. Continue then reaches the create step, which **drops the request silently** when a Bill To save is in flight.

Code (ShopView/shopview @ d33536deb3cc0ecb0f6fa51e7b415d81fc84448d = the staging build):
- `app/src/components/ts/billing/Invoice.vue` L2166–2173 `createInvoice`: shows the warning and **returns**, so the run lock taken in `onCreateInvoiceRequested` ends and the Bill To picker unlocks while the warning is still opening.
  https://github.com/ShopView/shopview/blob/d33536deb3cc0ecb0f6fa51e7b415d81fc84448d/app/src/components/ts/billing/Invoice.vue#L2166-L2173
- L2286–2291 `confirmOverDiscount` (Continue) → `doCreateInvoice` → `initCreateInvoice`.
  https://github.com/ShopView/shopview/blob/d33536deb3cc0ecb0f6fa51e7b415d81fc84448d/app/src/components/ts/billing/Invoice.vue#L2286-L2291
- L1957–1967 `initCreateInvoiceImpl`: `if (isMutating(changeBillTo) > 0) return Promise.resolve();` — no message, no retry. Its comment assumes "the run lock keeps the Bill To picker shut from the press to here", which is not true on the discount-warning path.
  https://github.com/ShopView/shopview/blob/d33536deb3cc0ecb0f6fa51e7b415d81fc84448d/app/src/components/ts/billing/Invoice.vue#L1957-L1967

## Test data (staging, left in place, ZZAUTOTEST)
- Customer **BT-S10-10 Original 73506** (existing Bill To test customer), asset 2020 Western Star BT-S10 Unit, contact **ZZAUTOTEST SV14445** (created).
- Work orders seeded at US Location, each: one fixed-price $100 line "ZZAUTOTEST SV-14445 line" (completed with a tech story), whole-order discount **"ZZAUTOTEST big discount" $90,000** (excess $89,900): S-45612, S-45617, S-45620, S-45624, S-45625, S-45626, S-45632, S-45634, S-45635, S-45640, S-45641. Several now carry invoices from the normal-path runs. Extra empty WOs from the location probe also exist (one per location, no lines).
- Bill To choices used: **10 Trucking**, **2 Trucking**.

## Set-up facts learned
- Adding a discount needs a QuickBooks discount item **for the location you are switched to** (the check reads the current location, not the work order's). Lethbridge/Heavy Duty have none on staging; **US Location** has QuickBooks connected with fee + discount items set.
- Header Create Invoice is disabled until the work order has a **contact** ("Contact must be selected for this work order before invoicing").
- US Location has no canned lines: create a line with `fixed_line_total` + the three required flags; completing it needs a tech story first.

## Not tried
- A real slow connection (only simulated by delaying two requests in the test browser).
- Two browser tabs changing Bill To at the same time (a different problem).
- Production (Bill To is not released there yet — "ahead of the Bill To release").

## Update 18 Dec 2026 ~05:45 UTC — how Goku found it, and screen-only attempts

### How Goku found it — MOST LIKELY the automated code review, NOT CONFIRMED
_Corrected 18 Dec 2026 ~05:55 UTC: an earlier version of this section stated it as fact._

Most likely source (circumstantial — same problem, same code, Goku = Damjan): finding **SR-55** in the automated self-review (Claude + Codex reviewers) on Damjan's PR #4999 [SV-4235], posted 16 Dec 2026 and repeated in later rounds:
> 🟠 **SR-55** `app/src/components/ts/billing/Invoice.vue:720` — The discount warning can release the Bill To lock before confirmation _(pre-existing)_

https://github.com/ShopView/shopview/pull/4999#issuecomment-7765856271 — listed under "Follow-ups — do not block this PR". No reproduction steps, no API call, no screen test are given there.

Not proven: that this is what Goku reported. The ticket says he reported it on 17 Dec (SR-55 first appeared 16 Dec); his message to Dipesh is not visible to us (probably a DM). SR-55 is not mentioned anywhere else on GitHub or in searchable Slack. Dipesh (Slack, 18 Dec) could not reproduce either and has asked Goku how he produced it; no reply seen yet. **Only Goku can confirm.**

### Screen-only attempts (Chrome's own DevTools network throttling, human-paced clicks)
Method: open the Bill To list once and close it (ordinary click, so the names load instantly later), turn on Chrome network throttling, click Create Invoice, open Bill To the moment it unlocks, pick, press Continue when the warning shows.

| Run | Throttling | What happened | Reproduced? |
|---|---|---|---|
| ui-slow3g (S4-45647) | Chrome "Slow 3G" (2 s latency) | picker unlocked at 15.6 s; with a 0.6 s pause the warning was already up | No |
| ui-slow3g-fast (S4-45649) | Chrome "Slow 3G" | picked 10 Trucking at 15.7 s (save started), warning at 17.6 s, **save finished 0.17 s later**, Continue at 0.25 s → invoice created | No — missed by 0.17 s |
| ui-custom4s (S4-45651) | custom 4 s latency | page too slow to respond: the pick landed after the warning covered the list | No |

Why uniform throttling rarely hits it: Chrome slows the warning's download and the Bill To save equally, so the save finishes almost exactly when the warning appears. The failure needs the **Bill To save to be slower than the warning** (e.g. a slow server response to that one request) — which is what the earlier targeted runs did (2 of 2 reproduced).

Honest status: **reproduced 2/2 only with the Bill To save delayed on its own (simulated in the test browser); 0/3 with screen-only means; 0/many at normal speed.** The code path is real (SR-55 + `initCreateInvoiceImpl` silent return), but an ordinary user is very unlikely to hit it.

## Jira comment posted — SV-14445 comment 83994 (18 Dec 2026, ~07:00 UTC)
QA lead asked for: what we tried, the PR reference, reachability (screen / API), the only way to reproduce, and a screen recording. Recording: QA lead said yes; voice-over: NO; technical section: NO (one-line code reference kept per Rule 124).
- Recording 1 `rec/SV-14445_1_normal-speed_protections.mp4` (S-45731): 29.4 s → 20.8 s, 7 still stretches cut, idle removed 8.6 s.
- Recording 2 `rec/SV-14445_2_reproduction_slow-save.mp4` (S-45732, comparison only: warning code held 3 s, Bill To save held 6 s): 37.4 s → 26.8 s, 11 cut, idle removed 10.6 s. Log: Continue 23.37 s, no invoice request until the retry at 32.01 s; afterwards S-45732 invoiced, Bill To 10 Trucking.
- Frame grids checked for both (every step + caption visible).

Pre-post gate: staging marker re-read at post time = v26.50.3-d33536d, last-modified Thu 17 Dec 2026 12:22:08 GMT, etag 5b7a817b… (same as all runs). Ticket re-read: moved to **Code Review** (01:54 CST) with test case C10006545 + run 62 added; 0 comments before ours. Dipesh's fix **PR #5071** "[SV-14445] Wait for Bill To before creating a discounted invoice" (opened 06:54 UTC) reproduced locally "with delayed warning and save requests" — same method as ours. Production: `POST /api/work-orders/change-bill-to` → 404 on v26.50.3-108db2b (Bill To not released). Text scan: no AI/tool names. Read-back: attachments 66317 png 554,964 B · 66318 mp4 754,286 B · 66319 mp4 611,118 B (all equal local sizes); comment media order png → recording 1 → recording 2.

Learning check: new facts already in playbook §BJ (seed recipe, US Location discount item, contact gate, test ids). New: per-request network holding is what reproduces front-end races; Chrome uniform throttling slows both sides equally (recorded in findings). Nothing else new.
