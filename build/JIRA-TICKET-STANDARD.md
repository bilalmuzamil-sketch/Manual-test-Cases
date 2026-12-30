# The Jira ticket standard (every ticket we create or rewrite)

**Canonical example: [SV-10804](https://shopview.atlassian.net/browse/SV-10804)** — *"Vendor credit puts its
tax into Parts Inventory instead of Sales Tax Expense"* (2 Oct 2026). The QA lead's ruling on it, verbatim:
*"Learn from this ticket creating model and save it forever with you as a standard. The tickets should be
like this."* Its body is saved at `build/sv10406-accountinghub-2026-10-02/SV-10804-description.txt`.
**Standing Rule 95 makes this standard mandatory and adds the before/after learning check.**

This document **supersedes** the ticket parts of `build/ANNOTATED-SCREENSHOTS-AND-BITEPROOF-TICKETS-GUIDE.md`
where they disagree (that guide still describes linking images from GitHub and a technical section).
Its Part 1 (how to annotate) still applies; image *quality and placement* now follow §5 below.

---

## 0. The test of a good ticket

**A first-time, non-technical reader understands the problem from the summary alone, and can reproduce
it by following the steps without asking a question.** Everything below serves that.

The three corrections that shaped SV-10804, so they are never needed again:

| What the QA lead said | What it means for every ticket |
|---|---|
| *"keep this ticket super straight forward … Small summary in a few line. Steps of reproduction Expected behavior: and mention from where that expected behavior is coming from and then the current behavior."* | Fixed layout, in that order (§3). Expected behaviour always cites its source. |
| *"you are using worlds like 1300 parts inventory. 6110 Sales Tax Expense … which the first time readers would be confused to understand."* | Plain words. No account codes, internal ids, endpoints or jargon (§4). |
| *"the image quality is not retina level they are hard to see"* | 2× captures, tight crops, captions under the image, embedded at half size (§5). |

---

## 1. BEFORE writing the ticket — the pre-ticket check (Rule 95, part A)

1. **Read this standard**, `build/LESSONS-INDEX.md` (scan by the shape of the problem) and the playbook
   recipe for the area (e.g. §AJ for returns/credits, §V.0 for attachments). Reuse; don't rediscover.
2. **Search Jira for a duplicate first** — on the plain symptom, the on-screen wording and the screen
   name, in **all statuses** (Rule 93). Read the closest matches.
3. **Re-read the source ticket live, newest comments included, right before filing** (Rule 59). On
   SV-10804 this found the PO had already routed the issue elsewhere (Chris Ward, comment 77800) — that
   went to the QA lead as a question, and the ticket was filed only after he said *"Yes file a new ticket."*
4. **Reproduce with brand-new data, more than once, ideally with different values** (SV-10804: three
   runs, two tax rates). The QA lead: *"DO not try proving it as a problem with the existing data,
   create new data."*
5. **Drive every step the reader will follow ON SCREEN** before writing it down (Rule 68). Steps done
   through the API during setup must be redone on screen, or left out of the steps. On SV-10804 this
   caught two steps that had changed (Add Part is an inline row; Receive opens a dialog on the work order).
6. **Capture the evidence at 2× while you are there** (§5) — the screens, and the row positions to mark.

## 2. Fields

| Field | Value |
|---|---|
| Type | **Bug** |
| Priority | **Medium**, always (the PO raises or lowers it) |
| Product Area (`customfield_10153`) | **Required — create fails without it.** Copy the source ticket's value (e.g. Accounting = id 10533) |
| Labels | copy the source ticket's — **except provenance labels** that describe where the *original* report came from (`source-intercom`, `ai-unverified-repro`, `powertools-*`): they would mislabel a ticket QA found (SV-11834, 27 Oct 2026) |
| Parent | the epic, where the source ticket has one; if the source ticket is parentless, leave it parentless and say so in your notes (Rule 52) |
| Links | **Relates** → the ticket you were testing, plus any ticket that will own the fix |
| Title | the problem in plain words, ≤ ~80 characters (Rule 69). SV-10804: *"Vendor credit puts its tax into Parts Inventory instead of Sales Tax Expense"* |

## 3. The body — always this layout, in this order

```
Found while testing [SV-xxxx|https://shopview.atlassian.net/browse/SV-xxxx]     <- only when it was found while testing another ticket

h3. Summary
<2–3 plain sentences: what goes wrong, in everyday words. No codes, no jargon.>
*Where it happens:* <"Reproducible on production, and also on the QA environment it was found on: <link>." OR "Only reproducible on the QA environment: <link>. It does not happen on production.">   <- Rule 128: try BOTH before writing; production too => steps, data, links and pictures all from production

h3. Steps to reproduce
Open <environment>: <link> (<login>, location <name>).
# <step with the exact on-screen labels in *bold*>
# ...
# <the step where the problem becomes visible>:
!01-<what-it-shows>-hd.png|width=<w/2>,height=<h/2>!          <- the image sits right after the step it proves
# <next step>                                                   <- fix the numbering after an image (§6)

*Fastest way to see it:* <deep link to an example already in the environment> <and the one click left>.

h3. Expected behaviour
<1–2 plain sentences.>
*Where this comes from:*
* [SV-xxxx|link]: <plain one-line meaning> — _"<short verbatim quote>"_
* <spec page + version + requirement, or the PO's answer + date>

h3. Current behaviour
<1–2 plain sentences.>
!02-<what-it-shows>-hd.png|width=<w/2>,height=<h/2>!
<"It happened on all N tries:" + a small plain table, one row per try>

Tested on <environment>, <date>.
```

**Rules for each section**
- **Summary**: a reader who stops here still knows what is wrong.
- **Steps**: numbered, every click, exact on-screen labels in **bold**, real test data named (Rule 50),
  nothing that needs a console or an endpoint. One clear path — not two alternative routes.
- **Expected behaviour**: comes from a document — a ticket, the spec, a PO answer (Rule 57), never from
  what the build does. **Always say where it comes from**, with a short verbatim quote. If no document
  covers it, it is a question for the PO, not a ticket (Rule 58).
- **Current behaviour**: what you saw, in the same plain words as the summary, then the picture, then
  the counts (*"all three tries"*).
- **No "Technical details" section** unless the QA lead asked for one on that ticket (Rule 84). Endpoint
  names, ids and raw responses go in the findings doc.
- Human QA voice, no AI fingerprint (Rule 65).

## 4. Plain words

- Describe **what happened**, not the system's internals: *"the tax was recorded as a tax cost"*, *"taken
  off the value of the parts in stock"* — not *"Dr 6110 / Cr 1300"*.
- **No account codes, internal ids, endpoint names, HTTP codes, field names, or accounting terms**
  (debit/credit, COGS) in the text a reader reads.
- An on-screen name appears **only where the reader has to find it**, with a plain explanation beside it
  the first time: *"the tax cost (Sales Tax Expense)"*.
- A verbatim source quote is allowed in *Where this comes from*, **after** the plain explanation of what it means.
- **Check it mechanically after posting:** grep the read-back text for account codes and jargon words.

## 5. Images — sharp, tight, explained underneath

- **Capture at 2×:** `open({env, cookies, vp:{width:1300,height:900}, dpr:2})` in
  `build/testing-tools/qa-session.mjs`. Widen the window when the screen is wider (the ShopView return
  page needs 1700).
- **Record the exact position** of each row you will mark with `getBoundingClientRect()`.
- **Build with `build/testing-tools/ticket_exhibit.py`:** `panel()` crops to **only the rows that matter**,
  draws a box and a numbered badge on each, and writes the explanation as **numbered plain sentences under
  the image**; `stack()` puts before/after panels in one image; `jira_embed()` gives the half-size embed.
- **Before/after in one image** when the point is a difference (SV-10804: "when the part was received"
  above "when the part was returned").
- **Name files by what they show**, ending `-hd.png`.
- **Something at the very edge of the screen** (a button cut off by the window edge): pad the screenshot with a striped grey strip, say in the title that the stripes are past the edge of the screen, and put the badge in the strip (SV-11661, 22 Oct 2026).
- **Look at every image before uploading**: nothing cut off at the edges, badges visible, no caption
  covering a value.
- **Upload as real Jira attachments** (`POST /rest/api/3/issue/{key}/attachments`, `X-Atlassian-Token:
  no-check`), never as external links (Rule 81). **Delete attachments that a new version replaces**, so
  the ticket only carries the current images.

## 6. Posting mechanics (proven on SV-10804)

1. Create with `POST /rest/api/2/issue` — wiki-markup `description`, fields from §2 (Product Area included).
2. Upload the images, then **re-PUT the description** so the `!file!` references bind to the uploads.
3. **An image between numbered steps restarts the numbering at 1.** Fix: GET the stored ADF via v3, set the
   second `orderedList.attrs.order` to the right number, PUT it back via v3.
4. Add the **Relates** links (`POST /rest/api/2/issueLink`).
5. **Read it back** (v3) and check: headings in order; images are `media type=file`, in the right places,
   at the right size; numbering continues; table rows; links; priority; no account codes or jargon; no AI
   fingerprint. The write response only echoes what you sent — the read-back is the proof (Rule 81).

**6. Then comment on the ticket it came from** (Standing Rule 135, 30 Dec 2026): link to the new ticket + one plain line on what it is about. Read it back. Example: SV-8736 comment 85317.

## 7. AFTER filing — the learning check (Rule 95, part B)

Before the turn ends, ask: **did anything on this ticket go wrong, get corrected, or work in a new way?**
For each yes, write it down **in the same turn** where it will be found next time:

| If it was… | Put it in… |
|---|---|
| a change to how tickets should look or read | **this standard** (and point §0 at the correction) |
| a new way to do something in the app or Jira | the **playbook** recipe for that area |
| a mistake, or a correction from the QA lead | a row in **`build/LESSONS-INDEX.md`** |
| something that must always be done | a **Standing Rule** in `CLAUDE.md` |
| repeated work a script could do | a tool in **`build/testing-tools/`** |

Then commit and push (Rule 29). If nothing needs adding, say so in the findings doc — *"learning check:
nothing new"* — so it is visible that the check ran.

## 8. A "remaining issue" comment to a developer (QA lead, 2026-10-03)
*"The comment is too big. We just need something like whats happening vs what it should be that is it."*
Keep it to: the mention · a title · **What's happening** (one line per issue, with one example on the branch) · **What it should be** (one line, naming where it comes from) · the screenshots. No full step lists, no tables, no "for reference" sections. Example: SV-8552 comment 77811.

## 9. When the fix is only partial (Standing Rule 97, QA lead 2026-10-03)
- The QA comment's first panel is **not green**: *"OVERALL QA STATUS: PARTIALLY PASSED"*, then one line — the details of what passed are below, and the remaining issues to be fixed are in a separate comment.
- The remaining issues go in **their own comment** to the developer, in the §8 short format.
- **Never** a "things I did not treat as faults" section. Anything that looks wrong goes to the QA lead as a question, with steps for him to reproduce it; he decides whether it joins the remaining-issues comment.
- Green *"OVERALL QA STATUS: PASSED"* only when every point is verified fixed.
- **Every item reported, including questions to the QA lead about a possible fault:** one line of what is happening · an annotated screenshot · plain steps to reproduce. No paragraphs. POs want to see it, reproduce it and assign it — nothing more (Rule 97(f)).
- **Remaining-issues comment layout (Rule 97(g)):** TOP = the PO's latest ask (linked), each failing item as one line + annotated screenshot + steps, then what it should be quoting the PO · `----` · BELOW = other items the QA lead approved, same form. Nothing below the line without his yes.

## 10. How a QA comment is WRITTEN — the SV-10323 model (the QA lead's own rewrite, 2026-10-06)
The QA lead rewrote my two SV-10323 comments himself and said: *"I expect you to keep your comments simple and
replicatable/runnable/understandable like this."* His versions are saved word for word in
`build/sv10323-note-attachment-org-check-2026-10-05/qa-lead-rewrite/` — **copy that shape.**

**What he changed, and what I do from now on:**
1. **One idea per line.** No sentence carries two facts. Long sentences became bullets or separate lines.
2. **The summary under the verdict panel is a short lead-in + bullets:** *"The main fix is working:"* then one bullet per
   result. No scope sentence (branch, build, check count) up there — that stays in the "How to see it yourself" part.
3. **Every reason is its own heading** — *"Why this is still Partially Passed"* — not a bold phrase inside a paragraph.
4. **Every source is quoted as a quote block on its own, introduced by who said it and where:**
   *"Nemanja stated in comment 77887:"* + `{quote}…{quote}`; *"Notifications Update V1 (version 27), S10-R5b states:"* +
   `{quote}…{quote}`. Never a quote buried inside a sentence.
5. **The finding is one sentence, with the key words in bold** — *"a **Technician with view-only Work Order access sees
   no** `For Customer` **checkbox at all**."*
6. **On-screen labels in monospace** — `{{For Customer}}` — so the reader can find the exact word on screen.
7. **Steps: one action per step.** *Open S2-17414* · *Go to Notes* · *Check any attached file* — never two clicks in one
   step.
8. **A question to a developer is laid out in labelled blocks, in this order:** the mention → **the question in bold** →
   *Currently, …* (one line) → the comparison (one line) → **Steps to Reproduce** → **Actual Result** → **Spec Reference**
   (quote) → **QA Checklist Reference** (quote) → was it introduced by this change? (one line) → the status and what closes
   it → **the screenshot last**.
9. **Plain, polite business English** — *"I asked Nemanja for clarification in comment 77937 on whether this is
   intentional."* · *"Once that is confirmed, and fixed if required, the ticket can be marked fully passed."*

**The test before posting:** could a PO who has never seen the feature read each line on its own, follow the steps
without asking anything, and see the source of every "should"? If a line needs re-reading, split it.


### §10.1 — A retest asked against one comment or ruling (SV-10323, 2026-10-07)
Scope the testing and the comment to **exactly that source**: quote it at the top, then a table with **one row per statement it makes** (every record kind, every permission level it names), each PASSED/FAILED, then steps for the failures and the pictures. Nothing it doesn't mention; nothing it does mention held back as a side question.

### §10.2 — A spec was updated and a retest asked against it (Standing Rule 99)
Open with the named check's verdict against the new text (`*Check N: PASSED against <rule> (version V)*`), quote the updated text, put the picture under it, then a `----` line and any remaining issue. Then update every earlier comment row the new text changes, in place, so no row contradicts the current spec. Canonical example: SV-10323 comments 78010 and 77936 (7 Oct 2026).

### §10.3 — Editing a comment that is already posted (Standing Rule 100)
Put an italic dated note at each edited section or row: `_Updated on <d Month yyyy>, <hh:mm> <TZ>: <what changed>._` or `_Added on …_`. If the comment has been edited more than once, open it with one line: `_First posted <time>. Edited at <time> (<what>) and at <time> (<what>)._` Take the times from the comment's `updated` field (team timezone, CDT/CST). Example: SV-10323 comments 77936 and 78010.

### §10.4 Steps that say exactly where (Standing Rule 101, 2026-10-07)
Every step = **where on the screen** + **the exact on-screen label** + **one action** + **what you should now see**.
- Good: *"In the top menu, click {{Work Orders}}."* · *"Above the list, on the right, click {{Search}} (the magnifying glass) and type S10599-17581."* · *"In that row's {{Status}} column there is a green {{Approved}} label. On its top-right corner sits a small blue circle with the number 4. Move the mouse pointer over that blue circle (don't click). A dark box appears that reads …"*
- Bad: *"Go to Work Orders, search S10599-17581 and hover the blue bubble on its status."* (no screen area; "blue bubble" is my own name; no click path; nothing says what appears).
- Small or hidden things (hover boxes, badges, icons, collapsed rows, menu items) get a **locator picture**: numbered boxes on every spot the steps mention, plus an **enlarged close-up**. Canonical: SV-10599 comment 78113, `05-where-is-the-blue-circle-hd.png`.
- **Walk the steps live, exactly as written, before posting**, and fix any label that differs.

## 11. Screen recording at the bottom of a QA comment — ONLY IF THE QA LEAD SAYS YES (QA lead 2026-10-07, Standing Rule 104)
**Ask first, on every new ticket:** *"Should the comment(s) on this ticket include a screen recording?"* Only on an explicit **yes** is a recording made and added; no answer or no = no recording. A yes on one ticket does not carry to the next.
When approved, the QA comment — **PASSED, FAILED or PARTIALLY PASSED** — ends with a **Screen recording** section: one real-time MP4 of the test being driven on the environment tested, with a visible pointer and plain captions naming each step and the value seen. It goes **last**, after the table, the pictures and the steps; the annotated screenshots are still required (Rule 64) — the recording adds proof, it does not replace them.
- **PASSED:** the recording shows the fix working (the reporter's flow, the key values).
- **FAILED / PARTIALLY PASSED:** the recording shows the failure reproducing, following the written steps, plus the parts that passed where they fit in the same run.
- Caption line under it: environment, build, date, and what values are seen. No login screen, no credentials (trimmed).
- Method: playbook §AK.


## Before-and-after pictures must say which is which (QA lead, 19 October 2026)
- A section titled "Before and after" only goes over a picture that has **BEFORE** and **AFTER** written on the picture itself, each part naming its environment, build and date.
- Use the ticket's own screenshot as BEFORE when it has one (label it "BEFORE THE FIX: the picture in this ticket", with its build and date).
- When no before picture exists (the view is not on Production and the ticket has no screenshot), do NOT use the "Before and after" title. Title it "What it looks like now (after the fix)", put an AFTER banner on the picture, and say in one line why there is no before.
- Words inside a picture such as "before opening" or "after Back" must not be confusable with before/after the fix; say so in the banner when they appear.
- Tool: `build/board-tech-view-bugs-2026-10-16/before-after-fix-2026-10-19/relabel.py` (banner with wrapped title).

## 12. Re-checking a ticket (Obsolete or otherwise) — the comment ends the question (Standing Rule 110, QA lead 19 Oct 2026)
- Behaviour now follows the PRD (or the PRD changed so it no longer asks for it) → green **OVERALL QA STATUS: PASSED**, a plain line saying the ticket is QA passed and why, annotated screenshots (Production vs Staging where production is the same), the PRD text quoted verbatim with its version, steps to see it → add the existing project label → move to Done (`jira_to_status.py`).
- Still fails → reopen, add the label, red **FAILED** comment tagging the developer (Rule 90 order).
- Never a neutral "re-check" comment that leaves the reader to decide. An earlier one is edited in place with a dated note.


## 13. Not a full pass? Two comments — PASSED first, still-to-be-fixed LAST (QA lead 2026-10-27, Standing Rule 115)
1. **Comment 1 (post first):** green panel starting **"WHAT PASSED — everything that passed is listed in this comment. What is
   still to be fixed (failed or blocked) is in the next comment below."** → before/after picture of what got fixed → table of
   passed checks only.
2. **Comment 2 (post second, so it is the last comment):** red FAILED / non-green PARTIALLY PASSED panel → **"Everything that
   passed has been posted separately in the previous comment. What is still to be fixed is below:"** → each failed item, each
   blocked item, then any question / smaller point, each with a plain one-sentence explanation of the requirement, an annotated
   picture, steps, and the requirement quoted.
3. Write for someone seeing the ticket for the first time: plain words before every requirement ID, no internal shorthand, the
   date Jira shows (Central time). A full pass stays one green comment.
Canonical example: SV-11631 comments 79620 + 79621.

## Code reference when the issue is in the code (Standing Rule 124, QA lead 2026-11-09)
Where the cause of a failed item, a developer question or a follow-up ticket lives in the code, add a short
**"Where it is in the code"** block after the picture: file path + line numbers as a GitHub permalink pinned to a
commit (`https://github.com/ShopView/shopview/blob/<full sha>/<path>#Lx-Ly`), one plain line on what is wrong there,
and which PR changed it or did not. Read the file at that commit; never guess lines. Example: SV-12214 comment 80479.

## Production check for anything reported from a QA branch (Standing Rule 126, QA lead 2026-11-09)
Every issue or follow-up ticket we report from a QA branch or staging is also checked on production. The ticket says plainly whether it happens **only on the QA branch** or **on production too**, and shows annotated screenshots of both, each labelled with environment, build marker and date. If production lacks the data, seed it or find production data that shows the same thing. First applied: SV-12410.

**When it happens on production too, the ticket uses production ONLY (QA lead 2026-11-09, verbatim: "You should give example from production only." / "And the steps of reproduction should be from production only too.").** The steps to reproduce, the fastest-way link, the example data, the picture(s), the current-behaviour numbers and the environment line all come from production. QA-branch and staging evidence stays in the findings doc, not the ticket. Only when the issue is QA-branch-only does the ticket's example come from the branch (with the production check stated). Canonical example: SV-12410 after its 08:26 CST rewrite.
