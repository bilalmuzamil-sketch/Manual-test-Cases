# 09 · TEST-EXECUTION — execute the cases against a build and record honest results

> **🛑 RULE 168 (QA lead 2026-12-19) — BEFORE TESTING ANY TMS TEST RUN, ASK WHICH WAY:** **TMS Evidence Run** (this skill: every test run and judged, results + screenshots into the run) or **Automation Hand-over Build** (Playwright scripts proved steady headless + headed for the QA automation engineer). Option text and both procedures: [`../TESTING-MODES.md`](../TESTING-MODES.md).

> **🔴 READ [`00-COMMON-CORE.md`](00-COMMON-CORE.md) FIRST.** Non-negotiable from it: the honesty bar ·
> **§16.0 finality (the branches are NOT final)** · the TestRail write discipline · **§4.1 union-only
> run sync** · §11.4 what a blocker actually blocks · secrets.
>
> **🔴 AND READ [`03-RUN-CHECK.md`](03-RUN-CHECK.md).** **This skill does NOT repeat it.** `03` owns
> *"can this case be executed at all, and is what I am seeing real?"* — the runnability test,
> **probes that cannot fail**, ruling out our own harness, reading the interface correctly,
> FE-blocks/BE-allows, role resets, seeding, what a deploy invalidates, the not-yet-built decision
> table. **Every one of those questions is answered in `03` before a result is recorded here.**
> Where this file names one of them, it is a **pointer**, never a second copy.

**Created 2026-08-26** as the canonical procedure of the **TEST EXECUTION & DEFECT REPORTING** lane
(router: [`16-TEST-EXECUTION-AND-DEFECTS.md`](16-TEST-EXECUTION-AND-DEFECTS.md)).

---


### 🛑 RULE 114 — THE EXPECTED BEHAVIOUR IS THE SOURCE'S EXACT QUOTE, AND IS NEVER CHANGED (QA lead, 2026-09-21)

**Verbatim:** *"NO, you MUST NEVER change the expected behavioer ever, save this as a rule forever."*

**You TEST AGAINST the Expected. You never edit it.** Not because the build cannot demonstrate it, not
because the state cannot be seeded, not because it contradicts the source, and not on an earlier
go-ahead — he has withdrawn that go-ahead for this field.

| Situation | What you do |
|---|---|
| cannot be run on this build | **Blocked**, reason in plain words (Rule 69's marker where it fits) |
| the state or permission does not exist in the product | **Blocked**, and report it |
| the Expected contradicts the source | **report it and leave the text alone** |
| the Expected quotes a source sentence that does not exist | **report it; never silently repair it** |

#### 114 (a) — EXTENDED 2026-09-21: THE EXPECTED MUST BE THE SOURCE'S EXACT QUOTE

**Verbatim:** *"the expected behavior should be the exact QUOTE from the specs/source, that MUST NOT
ever be changed. Save it as your rule for ever."*

1. Expected Results carry **the source's own sentence, word for word**, in a quotation, followed by the
   document, its version or page id, its section, and the date read.
2. **A paraphrase in Expected is a defect in the case** — it is our sentence, not the requirement, and
   it drifts. C55737's restatement widened *"hidden groups leak neither rows nor counts"* (a **group**)
   into a claim about **individual records**, which no source makes.
3. **A paraphrase presented AS the source's words is worse** — it cannot be caught by reading the case,
   only by opening the document. C55736 and C55737 both cited a §9 sentence the PRD does not contain.
4. **No source sentence covers it ⇒ there is no Expected to write.** Raise it (Rules 64, 58). Never
   compose one, never infer one from the build.
5. **Our plain-English wording still belongs in the case — outside Expected**, in the steps or a note
   under the quote.

Both halves bind: **(a)** the Expected is the quote · **(b)** the quote is never edited.

⛔ **Supersedes Rule 106's "ask permission to CORRECT the case's Expected".** Rule 106's
**reconciliation** stands and matters more than ever — compare the case's Expected against the live
source and the build every pass — but it now **ends in a report, never in a write**.

**Editable with his go-ahead:** preconditions · steps · title · the automation marker · the provenance
line below the Expected. **Never editable:** the Expected behaviour itself.

**Why there is no exception clause:** a rewritten Expected does not announce itself. The check goes
green, the run looks healthier, and the requirement it existed to defend is defended by nothing. A
false pass outlives a false defect — a false defect is argued down the same day; a false pass is
believed for years. Incident: C55736 and C55737, 2026-09-20 (full account in `RULES-61-ONWARD.md`
rule 114).


## PURPOSE, IN PLAIN ENGLISH

**Take a set of test cases that already exist, run them against a real build, and write down what
actually happened — accurately, with evidence, and without ever filling a gap with a guess.**

That is the whole job. It is not authoring, it is not rewording, it is not filing tickets. What comes
*out* of it is two things: **a truthful set of results**, and **a shortlist of candidate defects** that
go to [`06-DEFECT-PREP.md`](06-DEFECT-PREP.md) and its **admissibility gate**.

---

## MISSION AND BOUNDARIES

**THIS SKILL MUST NOT:**

- **author new test cases** → [`01-CASE-BUILD.md`](01-CASE-BUILD.md);
- **run a VIU wording pass** or change what a case *expects* → [`12-VIU.md`](12-VIU.md) → `03` + `01`;
- **file a Jira ticket** → [`06-DEFECT-PREP.md`](06-DEFECT-PREP.md), and **Rule 62's hold is active**;
- **touch a foreign case** (Rule 38) or a case TestRail flags **Automated** (Rule 71) without asking;
- **write anything to TestRail without explicit permission for that write, that pass** (Rule 6).

**CROSS-LANE FINDINGS ROUTE BACK TO THE MAIN SESSION (Rule 83).** A wording error, a missing case, a
source conflict or a foreign edit noticed while executing is **written up and handed back** — not
fixed in place.

---

# 1 · PICK THE RUN — and stay inside Rule 47 scope

**Rule 47: we keep OUR ACTIVE projects' runs COMPLETE and IGNORE every other run.** The active runs
are listed in the CLAUDE.md project index (`grep -n 'Active test runs' CLAUDE.md`) — **read it there,
because it moves.** As of 2026-08-21: **Filters 352 · Schedule 357 · Report Suite 359.**

**Before executing a single case, establish and write down:**

| # | Establish | How |
|---|---|---|
| 1 | **Which project** you are assigned to | Rule 2 / Rule 92 — **the QA lead NAMES it.** No project = no work |
| 2 | **Which run** covers it, and **who owns that run** | `get_run/{id}`. **These runs belong to other testers** — 352 Ahtasham Amjad · 357 Ayesha Khan · 359 Nebojsa Glavinic and Viktoria Videnovic |
| 3 | **Which cases are OURS** (`created_by = 3`) and which are **foreign** | Foreign cases are **executed only if the QA lead asks**, and **never edited** (Rule 38). Report both numbers: ours N / live total M |
| 4 | **Which cases are `Automated`** | Rule 71 — read-assess, then **hold for the QA lead**. If a pass changes one, **tell Vlad** (Rule 65) |
| 5 | **The build marker** you are executing against | `<meta name="app-version">` — see §2 |
| 6 | **The source currency** for this project | **Rule 81: source verification precedes build verification.** [`02-SOURCE-CHECK.md`](02-SOURCE-CHECK.md) §1 — and **ASK before spending the quota on it** |
| 7 | **When this was last executed** | **Rule 80: state the last-done date and ASK before re-running.** A check within the last 3 builds / 3 source versions **still counts** (Rule 77) — say so with its date rather than silently repeating it |

**A run is never created by this lane.** If the cases have no run, that is a Rule-34 gap to **report**.

---

# 2 · PIN THE BUILD — at the start, at the end, and at every deploy

**Record the build marker (`<meta name="app-version">`) and the branch/API host BEFORE the first case
and AFTER the last one.** Paste both strings into the execution log.

- **If the marker changed mid-pass, the branch was redeployed underneath you.** Do **not** silently
  continue: **`03` §6 decides what that invalidates** — a bug-fix deploy does not make a prior pass
  stale, a functional deploy invalidates three layers. **Record the split point** so every result is
  attributable to a known marker.
- **The URL is not the build.** A host can be redeployed, or point somewhere else entirely (the
  `sv8582` host returned **HTTP 502** while staging was healthy). **Prove the app is the one you think
  it is from the marker, not the address.**
- **Every result records the marker it was observed on.** A result without a marker cannot be aged,
  cannot be re-checked and cannot support a defect ticket (gate check **A1**).
- **Rule 91 — every verification claim in the report carries a freshness badge with its date:**
  **✅ ≤7 days · 🟠 8–14 days · 🔴 >14 days · ❌ never**. Tool:
  `build/testing-tools/verification_badge.py` (requires `--today`). **A bare tick is non-compliant.**

---

# 3 · EXECUTE CASE-BY-CASE — but BATCHED, never one tool call per case

**Rule 88: a session with direct tools must never bulk-read, and must not burn its context one case at
a time. SCRIPT THE BULK WORK, RUN IT, READ THE SUMMARY.**

| ❌ Never | ✅ Instead |
|---|---|
| `get_case` once per case, into context | **One scripted paged fetch** of the run's cases to a **file**; read a bounded summary |
| A tool call per case to record a result | **Accumulate results in a local file**, then **one batched write** (`add_results_for_cases`) — if and only if a write is authorised |
| Reading 200 case bodies to "get oriented" | `grep -n` / `sed -n '<a>,<b>p'` the one thing you need |
| A long interactive pass that dies with the session | **Rule 75: long-running work runs DETACHED and SELF-COMMITTING** — launch it, it commits as it goes, and it survives the session |

**⚠️ AND THE PAGING TRAP THAT SILENTLY RETURNS NOTHING (core §3.3):** the TestRail API here takes
**ampersands throughout, no `?` anywhere** — `get_cases/1&suite_id=1&limit=250&offset=0`. The
`?limit=`-then-`.replace()` idiom in the older tooling **works only because the patch undoes the
conditional**, and when it breaks it **400s in a way that reads like an empty result set**. An unpaged
`get_cases` returns **250 sections and silently finds zero cases**. **Assert your counts against
`get_run`'s own `untested_count + passed_count + …` and STOP if they disagree.**

**Per case, the loop is:**

1. **Read the case's preconditions and steps** — and **execute them as written**, not from memory.
2. **`03` first: is this case runnable at all?** Preconditions satisfiable, data seedable, role
   obtainable, feature present. **Seed data and log in as the role — a data-state or a login is NEVER
   a blocker** (Rules 14 / 74, `03` §8.2).
3. **Rule out your own probe and your own instrumentation** (`03` §"probes that cannot fail"). **Over
   forty apparent findings were caught this way in two days and NOT ONE was a product fault.** A false
   absence looks exactly like a finding.
4. **Compare what you saw against what the case EXPECTS — and the expectation comes from the DOCUMENT,
   never from the build (Rule 57).** If the build differs, the case **keeps** the documented
   expectation and the difference becomes a **deviation**. Never "correct" a case to match the build.
5. **Capture the evidence for THIS case, in this run** (§4).
6. **Assign the status** (§5), **with a comment that a non-technical reader can act on.**

## 3.1 THE NAVIGATION MAP — READ IT BEFORE YOU NAVIGATE, APPEND AS YOU GO

**Before you go hunting for a screen a case's steps name, open `build/<project>/NAVIGATION-MAP.md`**
(Rule 27 — reuse the recorded recipe, never re-discover). If the project has no map, **start one from
`build/NAVIGATION-MAP-TEMPLATE.md`**. **The canonical convention — the row format and every guard — is
`03-RUN-CHECK.md` §9; read it there, it is not restated here.** In short:

- **Append the moment a path is confirmed live** — in the same pass, not as a later cleanup (Rule 93).
- **Observed live only.** Never infer a path from product source code, a spec, a design or another
  branch (Rules 12 / 57).
- **Navigation only.** A map entry is **never** cited in a case's Expected Results or provenance line,
  and **it is never evidence that the feature works** — the verdict still comes from observing the
  feature itself (step 4 above).
- **Rows are branch-specific** and carry the **Rule 91 badge with the date**; a stale row is a starting
  point — if it fails, re-observe and correct it in the same pass.

---

# 4 · EVIDENCE, PER CASE — captured in the run that produced the verdict

**Rule 12: VERIFIED MEANS OBSERVED, NEVER INFERRED.** A status is only as good as the evidence
captured **at the moment it was observed**.

Per case, capture: **a screenshot of the relevant screen** · the **build marker** · the **URL /
branch** · the **role and account you were really in** · the **exact test data, named as it appears on
screen** · the **date and time**.

- **Name the data. "Any" is barred** unless you have PROVEN it does not matter and said how. **The
  SV-8821 scar:** the steps said *"a pre-set (canned) job"* and named none; the real variable turned
  out to be a **missing contact person**, and the ticket was closed against us.
- **Redact at the point of capture (core §10). THIS REPO IS PUBLIC (Rule 82)** — no customer data, no
  tokens, no cookies, no session ids in a screenshot or a pasted response.
- **A failing case's evidence must already meet the defect standard** — full screen, URL/build visible,
  annotated, captioned. See **THE ANNOTATED-SCREENSHOT AND LAYMAN-TICKET STANDARD** in
  [`06-DEFECT-PREP.md`](06-DEFECT-PREP.md). **Capturing it properly the first time is free; going back
  for it after the branch moved is often impossible.**
- **Store it under the pass folder:** `build/<project>/execution-<date>/evidence/`, human-readable
  filenames (Rule 19), **committed as you go** (Rule 29 — the container and `/tmp` are ephemeral).

---

# 5 · RECORD THE RESULT — the honest-status rules

## 5.1 🛑 THE HONEST-STATUS RULE — THE ONE THAT MATTERS MOST

> **A CASE THAT WAS NOT ACTUALLY EXECUTED IS NEVER MARKED PASSED.** Not "it obviously works", not
> "the one above it passed", not "the same control on another screen was fine". **Untested is a
> perfectly good status. A false Passed is a lie that someone ships on.**

**Rule 12 in operation:** only mark Passed / Failed / present / absent **if it was observed live, with
evidence captured that run.** Anything not observed is **NOT VERIFIED** or **Blocked-with-reason** —
never inferred, and **never filled in to make a pass look complete.**

## 5.2 THE STATUS DECISION TABLE

| What happened | Status | What must accompany it |
|---|---|---|
| Ran it; the build did what the **document** requires | **Passed** | Evidence + marker |
| Ran it; the build did **not** do what the document requires, and `03` ruled out probe/harness/data/role | **Failed** | Evidence + marker + **a candidate defect** → `06` admissibility gate |
| **Something is off** — you are not sure the case, the data, the environment or the expectation is sound | **Blocked** | **The reason, in plain words**, and what would unblock it |
| The case cannot run because **the feature is not in the build** | **Blocked**, with the **NOT AVAILABLE ON BUILD** treatment (Rule 69, `03` §7) | Which feature, and the owning story — and it goes to the **deferred run list**, not a defect |
| The case is `Automated` | **Do not execute-and-change it.** Read-assess and **hold for the QA lead** (Rule 71) | If a pass did change it, **tell Vlad** (Rule 65) |
| The case is **foreign** (not `created_by = 3`) | **Do not execute unless asked. Never edit** (Rule 38) | Report ours N / live total M |
| Front end blocks it, back end still allows it | **Passed** — **Rule 24, this is not a bug** | The plain tester note; **the inverse IS a defect** |
| You did not get to it | **Untested** — leave it | Say so in the report. **Never a guess** |

## 5.3 BLOCKED — never skip, never guess

**A tester who is unsure marks the case Blocked. They never skip it and they never guess.** That is
the standing instruction, and it applies to us executing exactly as it applies to a manual tester.

**But Blocked is disciplined, not a shrug (Rule 68 / core §11.4):**

1. **Name what the blocker actually blocks** — a missing PO answer blocks the **verdict**, not the
   **runnability**; a missing permission blocks **one step**, not the case.
2. **Prove it real AND total** — *"we could not see a way"* is an assumption; *"we tried A, B and C,
   here is what each returned"* is a measurement.
3. **Check it is not self-serviceable first** — **a data state or a login is NEVER a blocker: seed it,
   log in as the role** (Rules 14 / 74).
4. **State the residual in two lines:** *"Blocked for X. Still possible under it: Y. Genuinely
   impossible until X clears: Z."* **A blocked item that never names what could still be done is not a
   report, it is an excuse.**
5. **The tell that this was skipped: a blocked item whose reason is a person's name.** The scar: on
   12 August, 14 Filters cases were classified *"waiting on Branko"* and treated as untouchable. **They
   were not.**

Every Blocked case gets a **manual revisit** against the current spec + build, and an **authorised**
correction.

### 5.3-a 🛑 THE ONE BLOCKED THAT IS *MANDATORY*: THE OWNING STORY IS NOT YET READY FOR QA (Rule 112)

**Added 2026-09-16 on the QA lead's instruction.** Everything above is about not using Blocked as an
excuse. This is the opposite case — the one place where Blocked is **required** and a Failed would be
wrong.

**The gate.** Before a failing case becomes a defect, read the **owning story's status LIVE** (never
from a handoff, a note or memory — Rule 100). Only **Ready for QA** and **Testing QA** admit a
defect. Any other status — In Progress, To Do, In Development, In Review, Blocked — means the
developer has not finished building the thing, so **what the screen does today is not the finished
behaviour and there is nothing to judge.**

**What to do instead — all four, every time:**

1. **Run the test anyway** and write down what you actually saw. The gate is on FILING, not testing.
2. **Mark the case Blocked**, never Failed, never Untested, never skipped.
3. **The comment carries:** which story or stories the case covers, **key + link** (Rule 8) · that
   story's status **read live, with the date** · the plain sentence that it is still in progress /
   not yet ready for QA so this cannot be judged · **what was observed**.
4. **Prepare the ticket anyway** if the finding looks real — picture, wording, sources — hold it, and
   say in the report that it is ready the moment the story moves.

**Plain-words template (Rule 103 — keys go below the reference line):**

> Cannot be judged yet. The part of the product this checks is still being built, so what the screen
> does today is not the finished behaviour. Observed on <date>: <one plain sentence>. No problem has
> been reported to the developers for this, on purpose. Re-run this once the work is handed to QA.
>
> ---REFERENCE---
> Covers SV-XXXXX (<status read live on <date>>) · run <n> · <case link>

**This does not weaken §5.3 above.** A case that fails for any reason *other* than an unfinished
story is an ordinary Failed, handled the ordinary way. And it does not override Rule 62: a story that
IS in Ready for QA still needs his per-ticket go-ahead. Full text: `build/rules/RULES-61-ONWARD.md`
rule 112.

## 5.3-b 🛑 THE FILING LOOP — WHO MAY BE MARKED WITHOUT ASKING, AND WHERE THE ONE STOP IS (Rule 113)

**QA lead, 2026-09-16.** This is the operating procedure for a run. Read it before the first result.

| Outcome | Ask him? | What you do |
|---|---|---|
| **Passed** | **No. Never.** | Write it into the run now, with what was observed. |
| **Blocked** (story not Ready for QA / Testing QA) | **No. Never.** | Write it now, with the §5.3-a comment. |
| **Failed** | **Only at the Jira button** | ↓ |

**On a Failed, in this order:**

1. **Write the Failed result into the run straight away** — the prepared comment MINUS the ticket
   number, plus a line saying the report is prepared and awaiting his go-ahead. Use the
   `ticket_held` path in `push_results_to_run.py`. **Never leave the case saying "not run" while a
   ticket queues**: that hides how far the batch has got, and he reads the run to know.
2. **Prepare everything, file nothing** — annotated picture, full comment, ticket body in the
   approved layout (Environment second-to-last, above Sources), owning story, sources. On disk.
3. **Give him the LIST** of failed cases, plainly, each self-contained (Rule 99), **and ask for the
   go-ahead on the FIRST one only. Then wait.**
4. **He audits and approves.** Create that one ticket: `Story Defect` · parent = the **owning
   story** · priority **Medium**.
5. **Append the ticket number to the comment already prepared** for that case and **post it into the
   case's result in the run.**
6. **Ask for the next. ONE AT A TIME — he confirmed this in so many words (2026-09-16):**
   *"Approving one means you will ask me if I am allowing you to create the 2nd jira ticket again,
   and then you will create it after gettig my approval, and then will ask me to create the other
   one after that and so on."* **N failures = N asks = N approvals.** There is no batch and no
   "he approved the pattern". The only thing that runs ahead is the TESTING.

**🛑 AND THE BIGGER HALF:** *"For anything else besides creating ticket on Jira you will NOT wait
for me and will keep yourself unblocked."* The Jira button is the **only** place a pass stops. An
expired login, a missing record, a role without a permission, a screen needing data that does not
exist, a broken tool — none of those is a reason to write back or to go idle (Rules 107, 105).
**And keep testing while a report waits for approval.** Full text: `build/rules/RULES-61-ONWARD.md`
rule 113.

## 5.4 🛑 WRITING RESULTS TO TESTRAIL — the repo rule, and it is narrower than you think

> **CORE §4.1: "Never write a RESULT to another tester's run. Log only Passed cases to a run at all,
> and only with permission; keep Failed / Retest / Blocked local."**

**Runs 352 / 357 / 359 belong to other testers.** So the default posture of this lane is:

- **Results live LOCALLY**, in the pass folder, committed — `RESULTS.md` / `results.csv`;
- **Nothing is written to a run without the QA lead's explicit permission for that write, that pass**
  (Rule 6). **A permission to execute is not a permission to write.**
- **Even with permission, only Passed goes to another tester's run.** **Failed / Retest / Blocked stay
  local** and are reported to him — because a Failed we wrote into someone else's run is a verdict on
  their work that they did not agree to.
- **Snapshot before you write** and **verify after**, on the **graded fields only** —
  `status_id · comment · defects · elapsed · version · assignedto_id · created_by · created_on ·
  test_id · case_id · id`. **`case_title` and `case_refs` are ECHOES filled in at read time**, so a
  whole-record compare reports a false *"results changed"* and stops a clean batch (core §3.4).
- **Per-write audit log** (Rule 50): operation · C-id · HTTP status · verification result.
  ***"200 OK" alone is non-compliant.***

---

# 6 · THE RETEST LOOP

**A Failed case is not finished — it is halfway.**

1. **Re-run it from the written steps**, in a second run, on a **proved-unchanged marker.** This is
   simultaneously gate check **A1** — *reproduced twice on the current build* — so **doing it here
   costs nothing later**, and skipping it means going back when the branch may have moved.
2. **If it does not reproduce, it is not a Failed** — it is an **intermittent observation.** Say
   exactly that, record both runs, and take it to the QA lead. **"Cannot reproduce" is the cheapest
   refusal there is; never hand it over.**
3. **If it reproduces, open a `DEFECT-CANDIDATE-<id>.md`** and run the **admissibility gate** in
   [`06-DEFECT-PREP.md`](06-DEFECT-PREP.md). **Do A3 (is it unfinished work?) and A4 (already
   reported?) EARLY — they are cheap and they kill findings before you spend the evidence budget.**
4. **After a fix lands: re-test on the NEW marker**, and record it as a new observation with a new
   date. **`03` §6.3 — a regression IS possible in a case we already passed; say so.**
5. **Ticket status is never evidence about the build.** A fix shipped while **SV-8851** stayed Open;
   **SV-8843 and SV-8847** were closed *obsolete* and still reproduced byte-identically. **Only the
   build tells you what the build does.**
6. **An `EXPECT FAIL` case carries all three outcomes** (Rule 61): fails exactly as described → mark
   **Failed**, raise nothing new · fails **differently** → a **NEW** problem, report it · **passes** →
   the fix shipped, **tell the QA lead.**

---

# 7 · KEEP THE RUN IN SYNC WITH THE CASES — union only

**Rule 34: new or updated cases must appear in the run.** But the sync itself is **the single most
destructive call we make.**

> **🛑 `update_run` REPLACES the selection. A PARTIAL `case_ids` LIST DELETES THE OMITTED TESTS **AND
> THEIR GRADED RESULTS**, AND THEY CANNOT BE RECOVERED.**

**The procedure is core §4.1 and it is not restated here beyond its shape** — read it there before
running it:

```
0. CONFIRM EXPLICIT PERMISSION FOR THIS RUN, THIS PASS   ← never implied; an add_case approval is NOT a sync approval
1. get_run/{id}          → include_all true? nothing to do
2. get_tests/{run_id}    → the run's CURRENT case_id list   (assert the count against get_run's own totals)
3. get_results_for_run   → SNAPSHOT every result BEFORE writing, and COMMIT the snapshot
4. update_run with sorted(set(current) | set(new))          ← THE FULL UNION, never a partial list
5. verify: counts as expected, case_id sets equal BOTH ways, EVERY prior result present BY ID,
           include_all still false
```

> **🛠️ THE TOOL DOES STEPS 1, 2 AND 4 FOR YOU, AND WRITES THE RESULTS TOO —
> `build/testing-tools/push_results_to_run.py` (proven live 2026-09-07, run R417, 120 cases).**
> **📸 Rule 130 (2026-10-14): make annotated screenshots for every Passed/Failed (`"pictures"` per case), ASK the QA lead whether to add them with the result comments, and pass his answer as `--screenshots yes|no` — the tool refuses without it; `--attach-only` adds pictures to results already posted.**
> It computes the union and **asserts it never shrinks**, emits block `<p>` paragraphs so the comment
> does not collapse into a wall of text, and **REFUSES to write** if a Failed/Blocked result has no
> plain "What needs to be done" (Rule 7) or if a non-Passed result is headed for a shared run without
> `--allow-non-passed`. **Always `--dry-run` first: TestRail results are APPEND-ONLY — there is no
> `update_result`, so a badly formatted push can never be edited, only superseded, and both rows stay
> in the history forever.** Full recipe, the five traps and the formatting table:
> **`build/APP-ACTIONS-PLAYBOOK.md` §W**. Step 0 below still applies — the tool does not ask
> permission for you.

- **Step 0 is not optional** and was missing from the procedure until 2026-08-13. **These runs belong
  to other testers.**
- **SCOPE THE EXECUTOR TO ONE RUN.** The canonical
  `build/testrail-run-sync-2026-07-31/sync_runs_EXECUTOR.py` carries a **multi-run `SCOPE`**. Copy it
  with `SCOPE` cut to the single authorised run (the proven-safe 2026-08-05 practice,
  `tools/run_sync_357_only.py`). **Do not run the multi-run form.**
- **Foreign cases are never added to a run by us** (Rule 38).
- **Our coverage is measured against the CASE SUITE under our group — never against anyone else's run
  selection.** A frozen selection on Filters 352 once made a reviewer see **coverage gaps that did not
  exist** and cost a wasted review cycle.

---

# 8 · THE DELIVERABLE

`build/<project>/execution-<date>/`:

| File | Contents |
|---|---|
| `EXECUTION-LOG.md` | Per case: C-id + link (Rule 8) · status · marker · timestamp · role · data named · evidence path. **The build marker at pass start AND pass end** |
| `RESULTS.md` / `results.csv` | The results, **held locally** — the source of truth until a write is authorised |
| `evidence/` | Screenshots and captures, **redacted at capture**, human-readable names |
| `BLOCKED.md` | Every Blocked case with its **decomposed** reason and its **residual** two lines |
| `DEFERRED-RUN.md` | Cases deferred because the feature is not in the build (Rule 69 / `03` §7.4) — **not a TestRail run** |
| `DEFECT-CANDIDATE-<id>.md` | One per candidate defect — **the admissibility gate**, `06` |
| `RECHECK-QUEUE.md` | Rule 49/60 — **the branches are NOT final**; every provisional verdict queued for re-check |
| `RUN-SYNC-AUDIT.md` | Only if a run write was authorised: the snapshot, the union, the per-write audit lines |

**Every report ends with "OUTSTANDING — what I need from you" (Rule 36)** — *"nothing outstanding"* if
that is true, **never omitted** — and `build/OUTSTANDING-ITEMS-REGISTER.md` is kept current.

**Report action-first, plain language, table-form (Rule 70):** *What I did / What needs to be done /
Other actions*. **Every Failed or Blocked cell carries a plain "what needs to be done"** a
non-technical QA can act on — **never a bare status** (Rule 7).

---

# 9 · GUARDRAILS

- **G1 — A case not executed is never Passed.** Untested is honest; a false Passed is not.
- **G2 — The expectation comes from the document, never the build** (Rule 57). The build gives us
  exactly two things: **the on-screen labels, and the pass/fail verdict.**
- **G3 — The branches are NOT final until release day** (§16.0 / Rule 91). **Verdicts are PROVISIONAL,
  a gap is possibly-unfinished, and Rules 49/60 are in force.** Queue every provisional verdict.
- **G4 — Nothing is written to TestRail without explicit permission for that write, that pass**
  (Rule 6); results into another tester's run are **Passed-only**, and the run sync is **union-only**.
- **G5 — No Jira ticket is created here. Rule 62's hold is active** — and it is **temporary with a lift
  condition**, so **check whether it lifted; do not assume either way.**
- **G6 — Automated cases (71) and foreign cases (38) are hands-off.** Report, never edit.
- **G7 — Commit after every step, path-scoped** (Rule 29): `git add -- <paths>`, **never `git add -A`**.
  **Run `python3 build/testing-tools/scan_secrets.py --staged` before every commit; exit 1 = REFUSE.**
- **G8 — Rule 90 budget:** report your spend; at **50 %** of your own budget compare spend against
  progress and **STOP AND REPORT** if spend is outpacing it. **Never touch the reserve.**

---

## WHAT THIS SKILL DOES **NOT** DO

| Not this | Use |
|---|---|
| Decide whether a case *can* be executed, or whether what you saw is real | **[`03-RUN-CHECK`](03-RUN-CHECK.md)** — **first, always** |
| Prove we hold the current version of every source | **[`02-SOURCE-CHECK`](02-SOURCE-CHECK.md)** (Rule 81 — before build work) |
| Author, reword or repair a case | **[`01-CASE-BUILD`](01-CASE-BUILD.md)** |
| Turn a Failed into a ticket | **[`06-DEFECT-PREP`](06-DEFECT-PREP.md)** — **the admissibility gate**, then stop at the button |
| Hand the suite to a manual tester | **[`04-TESTER-READY`](04-TESTER-READY.md)** (§6 / §6.1 the defects workbook) |
| Put the results in the completion report | **[`05-PROJECT-REPORT`](05-PROJECT-REPORT.md)** |
| Ask the PO whether the behaviour is even wrong | **[`07-PO-QUESTIONS`](07-PO-QUESTIONS.md)** |
| Establish what a killed pass actually landed | **[`08-RECOVER`](08-RECOVER.md)** |

---

## 🛑 WHICH STANDARD A CASE IS JUDGED AGAINST — AND HOW NOT TO MIX THEM

**This pattern RECURS.** The QA lead, 2026-09-15: *"We would need to test similar test cases in
similar fashion in future too where we will be upgrading our existing features again, but you have
to make sure that you never mix and make blunders."* So this is not a one-off exception to be
hoarded for Global Search — it is how an upgrade project is tested, and it will be set up again.
What must never happen is mixing it with ordinary feature testing.

### The two kinds, and what each is judged against

| Kind | The question it asks | The standard |
|---|---|---|
| **Regression** (old version → new) | *A person can do this on the live product today. Can they still?* | **The shipped OLD version, on production.** The new specification is context only. A requirement that permits the loss makes it a PO decision (Rules 96, 58), not an acceptable outcome. |
| **Feature** (everything else) | *Does the new version do what was specified?* | **The DOCUMENTS — Standing Rule 57.** Spec/PRD, the epic's stories, the PO's verified answers, the design, Figma, the technical design. From the build: the on-screen labels and the pass/fail verdict, nothing else. |

### THE DISCRIMINATOR IS THE CASE'S OWN SOURCE LINE — never the run, the folder or the project

**Both kinds live in the same run.** Run 415 holds **164 tests: 62 regression, 102 feature.** Judge
those 102 against "what production does" and every deliberate improvement becomes a defect. Judge the
62 against the new specification and every lost capability becomes acceptable. **Both blunders are
silent** — nothing errors, the results simply come out wrong.

A regression case **says so in its own Expected text** ("THIS CASE IS TESTED AGAINST V1, NOT AGAINST
THE V2 SPECIFICATION" / "the shipped V1 product IS the specification" / Standing Rule 109). **A case
that does not say it is not one, whatever its neighbours say.**

**Do not eyeball this. Run it:**

    python3 build/testing-tools/which_standard.py --cases <CASES-FULL.json> --list
    python3 build/testing-tools/which_standard.py --cases <file> --assert-all regression

It classifies every case by its own source line, says loudly when a set is MIXED, and `--assert-all`
exits 1 unless the set really is all one kind. Run it **before** judging a suite, not after.

### Setting up the next upgrade suite

1. **Get it in writing, for that suite by name.** "We did this on Global Search" is not authority for
   the next one. Quote him in the project's own folder, as
   `build/global-search/regression-2026-08-26/WHAT-THIS-SUITE-IS-TESTED-AGAINST.md` does.
2. **Put the standard in every regression case's own source line**, so the case carries its own
   authority and `which_standard.py` can see it. A case whose standard lives only in a README is a
   case the next session will misjudge.
3. **Keep the two kinds separable** — a section, a flag, something — and never assume a run is
   uniform.
4. **Where the live product is the standard, a claim about what it does must be an OBSERVATION of
   it.** Not a reading of its source, not our own case text, not the new document's description of
   the old version (Rules 12, 100). On 2026-09-15 four tickets rested on an unobserved claim about
   V1; the QA lead checked production himself and three stood, one did not.

Granted so far, and nowhere else:

| Suite | Granted | Recorded in |
|---|---|---|
| Global Search V1→V2 regression (section 6769, run 415, 62 cases) | 2026-09-15 | `build/global-search/regression-2026-08-26/WHAT-THIS-SUITE-IS-TESTED-AGAINST.md` |

---

## 🛑 RECONCILE EVERY CASE AGAINST THE SOURCE **BEFORE** YOU JUDGE IT (Rule 106, extended 2026-09-15)

**QA lead, 2026-09-15:** *"MAKE it a rule and save in your Skills etc and wherever needed forver."*

Before judging a case — **before running it, not after it fails** — compare its Expected against the
governing document as it reads TODAY.

**Why the old trigger was not enough.** Rule 106 used to fire only when you were about to propose a
defect, which means only when the product FAILS. A case whose Expected disagrees with the source, and
whose product happens to match the case, **passes** — and is written up as verified, and nobody looks
at it again. That is a **false pass manufactured by our own test**, and it is worse than a false
defect: a false defect gets argued with by a developer the same day; a false pass is believed for ever.

**Four outcomes. Two of them are our fault, not the product's:**

| Case vs source | Build | What it is | What you do |
|---|---|---|---|
| agree | matches | a real pass | record it |
| agree | differs | a real defect | ask to file it |
| **disagree** | matches the **case** | **FALSE PASS — the case is the defect** | do not use the pass as evidence; ask to correct the case |
| **disagree** | matches the **source** | **FALSE DEFECT about to be filed** | the product is right; ask to correct the case, never raise a ticket |

**Doing this without breaking Rule 81** (sources are offered and gated; never pulled on your own
initiative): **read the governing source ONCE per pass, with his go-ahead, and reconcile every case
against that one live read.** Record page id, version and read date once in the pass folder and cite
it per case. One gated fetch per pass, not one per case. **A pass with no go-ahead reconciles against
nothing and says so** — it does not reconcile against memory, an extract, or `requirements.md`
(Rules 12, 100).

**Write it down:** `build/<project>/source-verify-<date>/` — one file listing every case checked, the
quote it was checked against, and which of the four outcomes it fell into.

> A case is a claim about what the product should do. **Check the claim before you use it to judge
> anything** — including when the product agrees with it.

---

## 🛑 BEFORE THE FIRST OBSERVATION — READ `build/skills/19-HOW-NOT-TO-TEST.md`

**Five wrong calls in two days (SV-10277 · SV-10279 · SV-10188 · SV-10211 · SV-10278) were ONE
mistake five times: the product was judged from a machine-readable PROXY instead of from the
screen** — a capped score number, an internal match label, a direct service call that could not
carry page context, a fixture whose other signals differed, and a stored permission list.

**The three moves that prevent it:** observe it **on the screen** through the control a person uses ·
**BUILD** the fixture so every other signal is held equal, and check it is **discriminating** (could
it have shown the opposite?) · take it **twice, alternating** (A, B, A, B) with a **positive
control** and the **build marker** recorded.

**Enforced, not advisory:** `assertBehaviour(...)` and `assertContextRuleMethod(...)` in
`build/testing-tools/probe_guard.mjs` refuse an unmeasured behaviour or ordering claim. A
requirement whose wording contains *"if the user is currently on …"* is **untestable by a direct
service call** and the guard throws.

**And a challenge — from a developer, from the QA lead, or from my own second thought — triggers a
RE-MEASUREMENT, never a reply.** Conceding and defending are both answers given without evidence.

**🛑 THE SPECIFIC CASE OF THIS HABIT — `build/skills/20-API-VALUES-VS-WHAT-THE-USER-SEES.md`.** What a
value read from an endpoint says is **evidence about the endpoint**, never a pass or a fail about what a
person sees. Twelve real cases, the three mechanisms that make the two disagree (different SURFACE,
different LAYER, different MOMENT), when an API read IS admissible, and the five questions to ask before
trusting one. Read it before the first probe of any pass.

---

## 🛑 RULE 115 — THE CASE IS NOT FINISHED WITHOUT ITS `spec.ts` (QA lead, 22 September 2026)

*"going forward we would need the specs for each test case too"* — and, asked what he meant:
***"Specs = spec.ts file"***.

**One Playwright spec per case, named with the C-id FIRST**, so a red result points at a case
without anybody cross-referencing:

```ts
test('C55716 — the record changed most recently is listed first', async () => { … });
```

It carries four things beyond the assertion:

1. **the source** it asserts — same document, version and section as the case's provenance line
   (54, 114). A spec asserting something the source does not say is the same defect as a case that does;
2. **the traps** that would make the measurement lie, commented where they bite — this, not the
   assertion, is what a spec is actually worth;
3. **a positive control** for any negative assertion (104) — *"nothing is returned"* proves nothing
   until the instrument is shown to work;
4. **`[expected to fail: SV-xxxxx]`** on anything reproducing a known fault, so red is recognised.

**Do NOT write one** for a case that cannot be fairly automated, or that needs a state the product
refuses to create. Name it in the suite's README with the reason instead — a test that goes red for
its own reasons is worse than no test, because it looks like coverage.

Lives in `build/<project>/e2e/`. **Secrets never enter a spec (82).**
Worked example: `build/global-search/e2e` — 48 tests, twelve traps encoded, README stating 194
executed against 48 automated and why each gap exists. Full text: `RULES-61-ONWARD.md` rule 115.

**🛑 AMENDED SAME DAY — AND THIS HALF IS BINDING:** *"per project and it as a backfill exercise.
Also we have to make sure that it does not slow us down."* **The probe you already write to execute
the case IS the spec** — write it as `spec.ts` rather than a throwaway and it costs nothing.
Never automate a check not yet run by hand. **Table-driven: one named test per case, not one file
per case.** The backfill rides along with work already happening on that project, never a sweep.
Costs more than running it by hand three times ⇒ don't write it, note it manual-only. A flaky spec
is deleted after two attempts, never nursed. **If a status ever reads "spent the day writing specs",
the rule has failed — raise it with him.**

## Tests passed on a ruling (Rule 114(d), amended 2026-10-13)
A test that passes only because of a ruling is rewritten so a new tester passes it without knowing the ruling (list + run links
first, one at a time, each approved). How the ruling is recorded in the test depends on WHO gave it:
- **The QA lead's own ruling:** one short dated line of what he decided ("QA lead decision, <date>: …"). Never our chat — no
  quoted question or answer, no option labels, no internal rule numbers.
- **Anyone else's ruling (Product Owner, developer, another lead):** quoted word for word, with who, date, where and a link.
Write with `build/testing-tools/safe_case_edit.py`; served-page scan before and after. Full text: `build/rules/RULES-61-ONWARD.md` rule 114(d).

## Rule 132 (QA lead 2026-10-20) — a result that is not Passed names its failing step(s) in bold, first
Every Failed / Blocked / Retest result opens with one bold line naming the test case's own step number(s) that fail or cannot
be done ("Failed at steps 6 and 10: …", "Blocked at step 5 …", "Retest — cannot pass from step 2 until …"), and the bullets
for those steps are bold. In the results JSON: `"failed_steps": "<that line>"`, `"bold_steps": [6, 10]` — `push_results_to_run.py`
refuses a non-Passed result without `failed_steps`. Correct an existing comment by EDITING it in the TestRail UI (the result's
Edit link; ~2–3 day window, L0475), never by adding a new one. Full text: `build/rules/RULES-61-ONWARD.md` rule 132.

## Rule 133 (QA lead 2026-10-20) — the ticket goes at the start of a Failed / Retest / Blocked case's title
- When a result names a ticket, the case title becomes `SV-nnnnn - <title>` (several: `SV-a, SV-b - <title>`); no ticket → no prefix. One prefix, replaced if the ticket changes.
- `push_results_to_run.py` does this by itself for what it posts; for a whole run: `python3 build/testing-tools/prefix_ticket_titles.py --run <N> --dry-run`, then without `--dry-run`.
- Never Vladimir's cases (38). Automated cases (`custom_atmstatus 3`) are HELD and listed — ask him, then `--include-automated`, then tell Vlad (71/65).
- Full text: `build/rules/RULES-61-ONWARD.md` rule 133.
- **Amended 2026-10-20: when the test PASSES, the prefix comes off** (both tools do it; same guards).

- **TMS (2026-12-10 amendment, clauses 9–11):** same rule on tms.shopview.com; only `defects` / "Follow the status here" count, a mere mention does not; after every posting batch run `python3 build/testing-tools/tms_prefix_sweep.py --run <N>` (dry run first).

## Rule 135 (QA lead 2026-10-23) — a Failed result's comment tells only the failure
After the bold failing-step line (Rule 132): 4–7 plain bullets for the failing step(s) only — what to set up (only what the
failure needs: record, window size, place) · what to do · what you see · what the test says you should see · what changed, if
it passed before. No bullet about a step that passed. Annotated pictures of the failure only (Rule 130 decides whether they are
attached). Then the ticket line and "what to do next". `push_results_to_run.py` refuses a Failed result whose `observed` has a
"Step N" bullet outside `bold_steps`. Old comments are corrected by editing them in TestRail's screen (L0475,
`comment-edits-1020/apply_edits.mjs`). Full text: `build/rules/RULES-61-ONWARD.md` rule 135.
**Rule 135(8), same day:** right under the bold failing-step line, "Fails against:" + the source's rule in its own words (document,
version, rule id) — pass it as `source` in the RESULTS json (the push tool refuses a Failed result without it). The ticket's
Description opens "What the PRD (or design …) requires:" with the quote, then "What happens instead:".

## 🛑 A TICKET PASSES ONLY WHEN EVERY LINE OF ITS DESCRIPTION IS SEEN IN EVERY VIEW IT NAMES (QA lead 29 Oct 2026, L0606)
*"never leave such gaps behind, make sure you do th proper thorough testing, your work should never bite me"*.
1. Before the first probe, draft the grid: `python3 build/testing-tools/ticket_coverage_gate.py --skeleton desc.txt --ticket KEY --surfaces "<every view/screen the ticket names>" > coverage.json` — one row per sentence of the description AND of "How to check".
2. Build each state for real (Rule 107) and READ IT BACK (time against the location's own zone, status, lead, line technicians) — a 200 is not proof. Every different way a sentence can happen is its own check (refused by a rule AND a save that fails).
3. Fill each cell: verdict, evidence file, what was seen, the read-back. A row on fewer views than the ticket names needs a `limit_reason` quoting the ticket.
4. `ticket_coverage_gate.py coverage.json` must exit 0 before "→ QA Status: Passed"; `post_qa_passed.py` refuses without `COVERAGE=`. Exit 2 = post Failed; exit 1 = keep testing.

## Fast-follow tickets (QA lead 21 Oct, restated 23 Oct 2026) — the test leaves the run
A Failed / Blocked / Retest test whose ticket carries the Jira label `fast-follow` is not kept in the run: correct its comment
(Rule 135(8) shape), then move the case to its suite's "Fast-follow" folder (create it if missing) and take it out of the run.
`build/testing-tools/fast_follow_sweep.py --run N --suite-root <id>` finds and moves them (dry run first). Learning L0561.
**Before moving a test to Fast-follow, and when a test flips Failed → Passed because the build changed to follow a newer PRD
(QA lead 23 Oct 2026, L0562):** read the PRD live, diff the rules the test relies on against the version it quotes, update
preconditions/steps that no longer match (Rule 114(b)), and list any Expected change for his per-case yes (114(c)); Automated →
his go-ahead, then tell the automation engineer. A tester must never fail a test on its OLD text.
**QA lead 23 Oct 2026 (L0565):** (1) a test fails only for the app's function/usability, harm to the client, or a PRD/source rule
(name which, quote it) — nothing else ever fails a test. (2) Never update a test's wording to a behaviour whose ticket is not yet on
PRODUCTION; check the production build first.

> **Rule 136 (QA lead 2026-10-26):** when a ticket passes QA — comment `→ QA Status: Passed` on the ticket AND a Passed result in each linked case's run; then read each linked case top to bottom, verify every needed change in the LIVE PRD/source (quote + version + rule id), make it everywhere in the case (Expected only to the verbatim source sentence), and list every changed Automated case (C-id + case link + run link) to the QA lead for the automation engineer. Full text: `build/rules/RULES-61-ONWARD.md` rule 136.

> **Rule 142 (2026-11-13):** a developer's "kept / known mismatch / not a bug / do not file" note is a fact, never acceptance — PRD covers it ⇒ test it; PRD silent ⇒ ask the QA lead the same day. Layout tests also use a long value with NO spaces. Before "suite done", list every kept item and who decided it. Full text: `build/rules/RULES-61-ONWARD.md` rule 142.


> **Rule 143 (2026-11-18):** before any ticket, any ask or any Failed result that rests on a comparison (staging vs production, after vs before a release), fill `COMPARISON.json` and run `python3 build/testing-tools/comparison_gate.py --check <dir>` — exit 0 or it does not go out. Full text: `build/rules/RULES-61-ONWARD.md` rule 143.

## Rule 167 (QA lead 2026-12-17) — testing status pages: automatic, hourly 7 AM–10 PM his time, Monday–Friday, until done
- When testing of a NEW suite starts on a QA site → create its QA-site status page (style https://claude.ai/artifact/UVnj6Ek1Azt5aZ9RN2w1oD, build from `build/bill-to/report/pages/`); when it starts on Staging → a separate Staging page (style https://claude.ai/artifact/SeNDKkFD7BvPfXKHEraShA). Give him both links.
- For each page: one scheduled task bound to the working session, `CRON_TZ=Asia/Karachi 58 6-21 * * 1-5`, prompt = the refresh recipe + "delete this task when the testing is complete". No weekend refresh. Silent refresh. Delete the task when that page's testing is complete and say so.
- Full text: `build/rules/RULES-61-ONWARD.md` rule 167.

> **Rule 169 (QA lead 2026-12-20):** whenever a test that already has a Playwright script is reworded (114(c), 136, 153, a ruling, a PRD change, a runnability fix), correct its script in the same pass and run it strict twice on the site so it does not fail or go flaky. Find it with `python3 build/testing-tools/script_for_case.py <case id>`. Full text: `build/rules/RULES-61-ONWARD.md` rule 169.

> **Before any Playwright work (Rule 168 amendment, QA lead 2026-12-20):** read `build/PLAYWRIGHT-PLAYBOOK.md` — mistakes never to repeat, traps already solved, speed-ups, the hand-over checklist; and before building a hand-over set, ask the QA lead the exclusion question in its §A (the kinds left out of the Bill To hand-over to Mudassir, with this feature's counts and my recommendation).
