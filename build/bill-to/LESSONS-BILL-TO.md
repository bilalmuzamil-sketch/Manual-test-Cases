# Bill To — everything learned (TMS run 62, 9–16 Dec 2026)

QA lead, 16 Dec 2026: *"Save in your learning everything you did for bill to testing and with that make sure that you also use the learnings from all previous testing you did, no learning should go in waste."*

**How to use this file:** read the section for what you are about to do, then open the cited learning (`python3 build/testing-tools/recall.py "<L-number or words>"`). Every Bill To learning entry (L0767–L0882) is cited below at least once. The detail lives in the entry; this file is the map. Facts about a site live in `build/SITE-FACTS.md`; how ShopView behaves on v26.50 lives in `build/APP-ACTIONS-PLAYBOOK.md` § "HOW SHOPVIEW WORKS ON v26.50.x"; the run's live status lives in `build/bill-to/PROJECT-STATE.md` and `RESUME.md`. All past learnings from every project are digested by area in `build/kb/DIGEST-BY-AREA.md`.

---

## 1 · What was done, in order

| Date | What happened | Learnings |
|---|---|---|
| 9 Dec | Run prepared on QA site qb1; sign-in to Staging, QA sites and QuickBooks measured end to end; seeding by API; first sections run; filing loop agreed | L0767–L0772, L0770 |
| 9 Dec | A defect drafted from the story + design alone was wrong → read the LIVE PRD section before any ticket; Slack etiquette for the story-defect thread | L0773, L0774 |
| 9–10 Dec | Sections 3–13 run on qb1: invoices, deposits, documents, reverse, delete payer, work order log, asset tab, internal work orders, maintenance | L0775, L0777–L0787, L0789, L0793 |
| 10 Dec | Accounting Hub went live on the QA site (and was down once) → some tests moved to Staging; Public API switched on for the org; IBS / CSV export; QuickBooks sending fixed | L0788, L0791, L0792, L0799, L0800, L0803, L0807, L0810 |
| 10 Dec | Customer portal tests moved to sv12289 (the site the portal accepts); emails read through plus-addresses + Gmail | L0790, L0801, L0805, L0811 |
| 10 Dec | Design tests by measurement against the design pictures on the TMS case | L0794, L0795, L0796 |
| 10–11 Dec | Defect quality: why 163 tickets ended Obsolete → genuine_gate.py; every Bill To ticket also to Slack; area word in front of every title; "A few words used below" | L0806, L0808, L0809, L0817, L0819, L0825, L0827 |
| 10–12 Dec | Build changed mid-day; filters remembered per user; retests of fixed tickets; PRD v30 → v32 handled losslessly | L0812–L0816, L0818, L0831, L0832 |
| 11 Dec | Staging checked for Bill To by its code, not its build number; "before" values for release day taken from ShopView AND QuickBooks | L0776, L0820, L0828 |
| 11–12 Dec | Rule 153 sweeps (tests passed on an answer rewritten so a new tester passes them); a Vladimir case corrected only on the QA lead's named go-ahead | L0821, L0826, L0829, L0830 |
| 12–14 Dec | Portal deposit test passed (and my own false "cannot run yet" on it); Jira "fixed" comments carry pictures; four tickets re-verified | L0833–L0836, L0838 |
| 14 Dec | Accounting Hub blocks Reverse on paid invoices → hide it in the test browser only; Nikola's and Dipesh's handover questions; PRD v33: six new tests added to the library and run 62 without losing results; five portal tests | L0840–L0849 |
| 15 Dec | Rule 159 audit (no non-Passed test without a ticket); Staging "before" data for every test that needs it | L0850, L0851, L0855 |
| 15 Dec | Playwright suite built (`build/bill-to/e2e`), run in queues on the QA site; screen changes on v26.50.x fixed script by script | L0852–L0854, L0856–L0858, L0865–L0867, L0870, L0871, L0873–L0876 |
| 15 Dec | Portal fixes SV-14101/14102/14105 retested; core outage test with Nemanja; SV-14105 closed with the new "never edit an earlier QA comment" rule; SV-14205 refund emails passed | L0859–L0861, L0868, L0869, L0872 |
| 15–16 Dec | Accounting Hub service down on the QA site (a redeploy had dropped the option) — found by probe, confirmed by Dipesh | L0877 |
| 16 Dec | 14 false passes from the auto-poster (failed/skipped tests leave test-finished-1.png with screenshots on) — corrected with Retest results; poster fixed | L0886 |
| 16 Dec | Staging results posted into run 62 with a picture per step (post_staging.py); Staging data traps; one admin session at a time → queued work; status page Staging-only | L0884 |
| 16 Dec | QA site destroyed, Bill To on Staging (v26.50.2-abda213); same sign-in works; suite runs on Staging with BT_APP + BT_WORKPLACE; /api/auth/me is 404 there | L0883 |
| 16 Dec | Three new portal refund tests passed (card reader "do not tap yet", Interac card); 17 failing scripts fixed to 224 of 225; C10000737's Expected changed on the QA lead's "A"; the part-sale credit chain re-learned from the playbook | L0878–L0882 |

---

## 2 · Before you start (sign-in, sites, sessions)

- **Sites:** qb1 and sv12289 share one backend (org Iron Ridge, location Fort Worth Fleet Center). The customer portal accepts sv12289 only. Builds change without notice — read `meta[name=app-version]` before every batch of results (L0812, SITE-FACTS).
- **Sign-in:** one `sv_sso_session` opens Staging and every QA site through the dev quick-login; it lasted from ~9 h to ~24 h. Keep spares from the QA lead in `/tmp/qa-cookies/`, and know which file each tool reads (L0770, L0818, L0880).
- **One admin session at a time:** a second quick-login as "admin" ends the first. Queue every browser run; a parallel worker waits for the queue's DONE line (L0878, L0875).
- **Container restarts on idle:** start long runs with the Bash tool in the background (2 h limit) and chain continuation scripts; never `setsid nohup` (L0865, L0875).
- **Shared sign-in remembers list filters** (Status "Imported" left by another test → empty list) — clear them first (L0813, L0880).
- **The Admin location can flip after restarts; the location switch is a submenu with shortened names** (L0778, L0780).
- **Find a screen or a rule by grepping the app's own code** — the public page files, or the source repo at the site's build (L0780, L0786, L0799, L0802, L0876).
- **Staging has Bill To?** `bash build/bill-to/stg/billto_on_staging.sh` (no sign-in; qb1 as control) — decide by code, not build number (L0820, L0850). Borrowed Staging sessions need `organization_features` in localStorage (L0748).

## 3 · Making the data a test needs (seeding)

- Customers, contacts, assets, work orders, part sales, deposits, invoices, payments are made by API with `ZZAUTOTEST` names — recipes in `run62/btapi.mjs` and `e2e/fixtures/api.ts` (L0771, L0775).
- **A fixed line's total replaces its parts** — use a parts line when parts must count (L0784).
- **Old data cannot be made through the API**; "old-data" tests compare against Staging before-values (L0816, L0826, L0828, L0851).
- **Change Customer lists only customers that have a contact** — give API-made customers a contact (L0816).
- **An asset changes owner by "Add To Customer" (duplicate VIN), not Edit Asset** (L0786).
- **Internal work orders** need Internal Work Orders on and an active Internal category; an internal customer needs `internal:true` + `default_internal_category_key`; read the work order's `internal_category` back (L0787, L0878).
- **Maintenance:** make a service due, then a work order from it (L0785).
- **Location with a custom Remit To** made on screen; the Remit Payment To block is saved on the invoice (L0779, L0789, L0796).
- **Parts:** work order parts go "In stock" and must be picked before Complete; part sale parts go "Quoted" → Authorize → pick (completes the sale). Stock a part yourself with `inventory/parts/create` + `bins` (L0881, L0882, playbook).
- **Public API** needs the org's "openapi" feature on (it can be switched on); key and spec on the QA site (L0791, L0799, L0800).
- **QuickBooks:** qb1 Fort Worth → company "QA 1 CA"; account mappings had to be re-pointed before anything sent; a ShopView rename also renames the QuickBooks customer; a saved QuickBooks session can look alive when it is not (L0768, L0769, L0803, L0804, L0822).

## 4 · Running a test (screen traps by area)

- **Customers / customer card:** card layout, Bill Invoices To field, two-click split, Save & close (L0771, L0772, L0781).
- **Work orders / invoices:** never close the window Create Invoice opens (it cancels the invoice); PO is stored on the work order; Add Deposit only while the work order is open (never Complete); the left card with the status pills is outside `<main>` (L0777, L0781, L0789, L0856, L0878).
- **Reverse:** Reverse undoes the invoice; Accounting Hub blocks Reverse on paid invoices — hide Accounting Hub in the test browser only for tests about the Warning window; reverse-first Change Customer on screen (L0814, L0830, L0842, L0844).
- **Deposits and payments:** where deposits are reversed; payment delete = confirm + "Reason *" window; a deposit-funded payment lists as $0.00 (L0775, L0874).
- **Credits:** Issue Credit window, applying a credit; part sale credits need Net 30 + Charge Account (playbook §Z.4) (L0784, L0882).
- **Documents / design:** design pictures are on the TMS case; a colour only the picture shows is a PO question; batch invoices print from a specific place; box PDF blocks for pictures; an invoice made behind the screen at a "To this address" location prints an empty remit (SV-14079) (L0779, L0794–L0796, L0810).
- **Reports / lists:** a wide report that scrolls is not a bug; a disappearing column on an empty list is not a fault (tables size to rows, production too); report Customer chips take typed full names (L0809, L0815, L0871, L0875).
- **IBS / export:** IBS without a connection; invoice CSV export; tab and posting traps (L0792).
- **"What must not change":** line status, authorizer and sales-rep calls, store credit, imported invoices (L0793).
- **Accounting Hub:** going live, where things show, numbering, import backlog, list filters; invoice reference follows the site's invoice prefix (match trailing digits); if nothing arrives, probe the service first (L0788, L0807, L0810, L0866, L0877).
- **Customer portal:** run from sv12289; contact sign-ups by plus-address + Gmail; Stripe test checkout; "Collect In Portal" greyed = no active location in the browser; refunds email the shop only; card reader "do not tap yet" and Interac from the test browser; negative test-account refund balance greys the refund button (L0805, L0811, L0833, L0859, L0872, L0879).
- **Emails:** plus-addresses of the QA lead's mailbox + the Gmail connector; yopmail is behind a CAPTCHA and mail.tm was refused (L0790, L0801).

## 5 · Judging and recording results

- **Expected comes from the LIVE PRD**, read in the same pass; a story or design alone is not enough (L0773; Rules 57, 106, 137).
- **Same on production ⇒ not a Bill To fault** — check production (screen, or its public code) before any question or ticket (L0815, L0876; Rules 121, 146).
- **Rule 140 gate before any ticket** — genuine_gate.py; stale windows and test-setup effects are not defects (L0782, L0808).
- **A blocker must survive the unblock ladder** — my own false "cannot run yet" (L0834; Rules 104, 157).
- **Results:** Passed / Blocked / Failed straight into run 62 with plain bullets and annotated screenshots; run item number ≠ case number; one ticket prefix in the title (L0813, L0814; Rules 113, 130, 132, 133, 148).
- **Tests passed on an answer are rewritten** so a new tester passes them (Rule 153) (L0821, L0828, L0829).
- **Vladimir's cases** change only on the QA lead's named go-ahead (L0814, L0830).
- **New tests from a PRD version** go into the library AND the run without losing any result (Rule 158) (L0832, L0848).
- **Release-day tests** wait for Staging with their before-values; they are an allowed exception to Rule 159 (L0850, L0851, L0855).
- **Post-release testing pattern borrowed from Credit Terms** (the release before Bill To): what worked testing a released feature on a live environment, and the COD-balance finding (L0823, L0824).
- **TMS title prefixes:** after every posting batch run `tms_prefix_sweep.py --run 62`; a ticket merely mentioned is not the test's ticket (L0797).

## 6 · Tickets, Jira comments and Slack

- **Ticket shape and genuineness:** Story Defect under the owning story; area word in front of the title; genuine_gate.py first (L0806, L0808, L0827).
- **Every Bill To ticket also goes to the Story Defects Slack thread**, Chris tagged, "found while testing Bill To"; no "Sent using Claude", no post-then-correct noise (L0774, L0817, L0825).
- **Jira QA comments** open with the QA status, carry annotated pictures inline, one comment per status; a ticket QA cannot finish goes to Blocked with the asks; **never edit an earlier QA comment to add later results** (L0835, L0836, L0838, L0861, L0869; Rules 154, 155, 162).
- **Slack drafts may not send** — confirm a post landed; give the exact message permalink and read the thread before saying a message is or is not there (L0861, L0863).
- **Passed ticket ⇒ QA Complete, label `QAcomplete`, empty QA Assignee set to the QA lead** (Rule 155) (L0837, L0839); **Blocked tickets: one comment per status, tag who can unblock** (Rule 162) (L0862).
- **Questions for the PO** go on Chris's question sheet with their own heading row (L0821, L0860).

## 7 · The Playwright suite (`build/bill-to/e2e`)

- Built 15 Dec: one test per passed run-62 case, named `<case id> · <title> @c<case id>` (L0852).
- Hidden Address 2 is a 1×1 clipped box; restricted roles run through switch-user and can leave the shared sign-in switched (L0853, L0858).
- Design cases automated by measurement, not by likeness (L0858).
- v26.50.x screen changes, fixed one by one (L0854, L0857, L0867, L0870, L0871, L0873–L0875, L0878, L0880–L0882).
- The detached queue can die silently — every check-in confirms it is alive first (L0864).
- Status 16 Dec: 224 of 225 in the hand-over count pass; handover spreadsheet `e2e/handover/…(15 Dec 2026).xlsx`; README "Status".

## 8 · QA lead rulings that shape how Bill To is tested

- Interruption is never a stop (Rule 150); a PRD ask the screen cannot do goes to Chris (L0783).
- No hourly check until he asks (L0840); status page refreshed when asked (L0841).
- Rule 112 exception for Bill To only (L0806).
- Handover answers from Nikola, Dipesh and Chris already handled — check before asking again (L0831, L0845, L0846, L0847, L0860).
- **Site facts sheet** (`build/SITE-FACTS.md`, Rule 156) exists because Accounting Hub on Iron Ridge was once treated as news; recall finds everything because every note is indexed (L0843, L0798).
- Portal "last checked on Staging" line corrected under 114(c) (L0855); C10000737 Expected changed on his "A" (L0882).
- Everything for him opens with "A few words used below"; his question quoted first (L0819; Rules 151, 161).
- Save how-ShopView-works learnings continuously, without being asked, retrievable by any session (L0882).
