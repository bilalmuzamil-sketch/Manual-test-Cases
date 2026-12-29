# INTEGRITY — CLAUDE.md archive + rule split, 2026-08-21

Standing Rule 50 (exhaustive then exact) byte-verification record for the split of
CLAUDE.md into `build/rules/`. Nothing was deleted; the whole former file is archived.

## The archive

- `build/rules/CLAUDE-FULL-ARCHIVE-2026-08-21.md` — sha256 `2d715d75530c41fecbfed34120f5891b8fae02959c2d2c7d1d9d0a2e4718ba9c`
- byte-identical to the CLAUDE.md it was taken from: **YES** (738210 bytes)

## Rule extraction byte-verify

- rule blocks found: **88** (expected 88); numbering exactly 1..88: **YES**
- rules region sliced from the archive — sha256 `9f48f1bd61a1ff970e842f9856646c985670bbc67719a2052e15450c4e505f01`
- the 88 extracted blocks re-concatenated in order — sha256 `9f48f1bd61a1ff970e842f9856646c985670bbc67719a2052e15450c4e505f01`
- **VERDICT: MATCH — nothing lost, nothing altered**

## Project-narrative extraction byte-verify

- project entries found: **7** ([1, 2, 3, 4, 5, 6, 7])
- project region sliced from the archive — sha256 `a0cf28b52db37b755957a0fb1e7a513d6fd9d7d08786dda398b754757eb69782`
- the extracted entries re-concatenated in order — sha256 `a0cf28b52db37b755957a0fb1e7a513d6fd9d7d08786dda398b754757eb69782`
- **VERDICT: MATCH — nothing lost, nothing altered**

## Where the text now lives

- `build/rules/RULES-01-20.md` — rules 1-20 (20 rules)
- `build/rules/RULES-21-40.md` — rules 21-40 (20 rules)
- `build/rules/RULES-41-60.md` — rules 41-60 (20 rules)
- `build/rules/RULES-61-ONWARD.md` — **rules 61-100 (40 rules) as of 2026-09-03**; 89-90 added 2026-08-21, 91-93 added 2026-08-21, **94 and 95 added 2026-08-26, 96 added 2026-08-26, 97 added 2026-08-28, 98 added 2026-09-01 (`924ee158`), 99 added 2026-09-02 (`5b6f0f8d`), 100 added 2026-09-03**.

  ### 🔒 THE RANGE-IN-FILENAME CONVENTION IS **RETIRED** (2026-09-03). THIS FILE IS NEVER RENAMED AGAIN.

  **THE NEW STANDING FACT:** the file is permanently **`build/rules/RULES-61-ONWARD.md`**. It holds
  rules 61 to the highest-numbered rule, whatever that number becomes. **ADDING A RULE MEANS APPENDING
  THE RULE AND UPDATING `CLAUDE.md`'s INDEX — THE FILENAME DOES NOT CHANGE, AND MUST NOT BE CHANGED.**
  A future session that "helpfully" renames it to `RULES-61-101.md` is reintroducing a retired defect.

  **WHY IT WAS RETIRED — the convention itself was the defect, not any one execution of it:**
  1. **Seven renames.** The file carried, in order, `RULES-61-93.md` → `-94` → `-95` → `-96` → `-97` →
     `-98` → `RULES-61-99.md`. Each rename forced a **repo-wide pointer sweep of ~40 references**.
  2. **Every sweep was a chance to leave a dangling pointer, and that repeatedly happened.** The cost
     scaled with the number of pointers while the benefit — a filename that restates a number already
     stated inside the file and in `CLAUDE.md`'s index — was **zero**.
  3. **It failed outright on 2026-09-03.** Rule 100 was appended but the rename was **deliberately held**:
     the appending session was scope-fenced out of the files holding **22 of the ~40 live pointers**
     (`build/skills/00-COMMON-CORE.md`, the four `build/handoffs/HANDOFF-*.md`,
     `build/testing-tools/automation_markers.py`) because parallel workers held them under Rule 83. A
     rename leaving 22 pointers dangling is strictly worse than a lagging filename, so it was held — and
     the repo then spent a period in which **the filename said `99` while the file contained 100 rules**,
     which is exactly the "a rule you never saw is a rule you will break" hazard `CLAUDE.md` opens with.
  4. **A range-free name makes the whole class of failure impossible.** There is nothing left to go stale.

  **THE RENAME HISTORY IS PRESERVED, AND OLD NAMES ARE STILL EXPECTED IN SOME PLACES.** A grep for any
  historical name must return **no LIVE POINTER**, but these classes of hit are correct and must NOT be
  "fixed": **(i) this rename-history block**, which names the old files on purpose · **(ii) dated evidence
  artefacts and archives** — `CLAUDE-FULL-ARCHIVE-2026-08-21.md`, `CLAUDE-MD-SIZE-DIAGNOSIS-2026-09-02.md`,
  `SECTION1-AND-AMENDMENT-AUDIT-2026-09-02.md` — which record what was true on their date · **(iii) the
  two sweep scripts' comments** (`automation_markers.py`, `check_rule_amendments.py`), which cite the old
  names to explain why they glob `build/rules/RULES-*.md` rather than hard-code a filename. Anything else
  is a broken pointer. **Re-derive, do not trust:**
  `git grep -noE "RULES-61-(ONWARD|[0-9]+)" -- . | grep -v "RULES-61-ONWARD"` — run 2026-09-03 after the
  rename; only the three expected classes remain.
- **⚠️ THE COUNTS IN THIS FILE GO STALE EVERY TIME A RULE IS ADDED.** (The *filename* no longer can —
  see the retirement above — but the counts still do.) They went stale on **2026-09-01** the moment rule
  98 landed and were still stale on 2026-09-02 (this file said "rules 61-97, 37 rules" while 98 and 99
  existed), which meant **the no-loss assertion below would have PASSED while silently missing two
  rules** — the same class of failure as the 2026-08-21 truncation. **Whoever appends rule N must update
  this section in the same commit**, and any session relying on the numbers must re-derive them rather
  than trust them: `grep -cE '^[0-9]+\. \*\*' build/rules/RULES-*.md`.
- `build/rules/PROJECT-HISTORY-ARCHIVE.md` — the 7 per-project narrative blocks
- `CLAUDE.md` — rewritten as a loadable INDEX (see its READ THIS FIRST header)

---

## RULE-BODY RESTRUCTURING, 2026-09-03 — FOUR RULES COLLAPSED INTO RULE 62 (`d1879102`)

**WHAT HAPPENED.** The QA lead's 2026-09-01 ruling — *"You are never supposed to create defect, you are
supposed to make the tests RUNNABLE"* — was live in Rule 62 and in `CLAUDE.md` §1, but **four rule
bodies still gave the opposite answer to a session that read only them.** Commit **`d1879102`**
(2026-09-03) propagated the ruling into those bodies. **No rule was deleted and no rule was renumbered;
the index stayed complete with no gaps or duplicates.**

| Rule | Disposition | Where its substance now lives | What STAYED, still live |
|---|---|---|---|
| **51** | RETIRED IN PART / subsumed | the **filing half** → Rule 62 **§62-T1** | the **API-reachability test** stays in rule 51 |
| **52** | RETIRED / subsumed | the **whole ticket-shape recipe + the eight-item evidence bar** (~27 KB, which read as a standing instruction to build a ticket) → Rule 62 **§62-T2** | — |
| **53** | RETIRED IN PART / subsumed | the **priority half** → Rule 62 **§62-T3** | ***never "restore" a field the QA lead has changed*** stays in rule 53 |
| **94** | RETIRED / subsumed | the **ten admissibility checks A1–A10** → Rule 62 **§62-T4** | — |
| **73** | RE-TITLED, not retired | headline is now *"WHEN THE HOLD LIFTS, THE GO-AHEAD IS PERMISSION TO RE-VERIFY — NOT TO FILE"* | the one-at-a-time discipline and the quality checklist, now gated to after gate (3) |

**WHAT MOVED vs WHAT STAYED, precisely.** The recipes moved **VERBATIM** into a new Rule 62 subsection
headed **"IF AND ONLY IF HE DIRECTS A TICKET: THE SHAPE"**. Each source rule **keeps its number**, its
**original headline preserved verbatim, marked superseded and dated**, a one-line summary of what it
used to require, and an **exact pointer** to its 62-T anchor. The still-live halves were left where
they were. Nothing was deleted.

**🛑 THE FAILURE MODE THIS CREATES, AND WHY THE ASSERTION CANNOT SEE IT.** The no-loss assertion below
**compares RULE NUMBERS ONLY** — it proves every number in a body has an index row and vice versa. It
is **completely blind to a row whose TEXT no longer matches its rule body's headline.** That is exactly
what `d1879102` produced: rules **51, 52, 53, 73 and 94** were re-titled in their bodies while
`CLAUDE.md` §2 still carried their **pre-2026-09-01 headlines**, so a session reading only the index —
which is what the index is FOR — got the retired answer and would have gone off to build a ticket. **The
assertion passed the whole time.** **⇒ WHOEVER RE-TITLES A RULE BODY MUST UPDATE ITS `CLAUDE.md` §2 ROW
IN THE SAME COMMIT**, and a headline sweep is a separate check from the number assertion:

```sh
# rows whose text has drifted from their rule body's headline — the assertion cannot find these
python3 - <<'PY'
import re
md=open("CLAUDE.md",encoding="utf-8").read()
rows={int(m.group(1)):m.group(2) for m in re.finditer(r"^\| \*\*(\d+)\*\* \| (.*?) \|$",md,re.M)}
for f in ["RULES-01-20","RULES-21-40","RULES-41-60","RULES-61-ONWARD"]:
    L=open("build/rules/%s.md"%f,encoding="utf-8").read().split("\n")
    for i,l in enumerate(L):
        m=re.match(r"^(\d+)\. \*\*(.*)$",l)
        if not m: continue
        n=int(m.group(1)); h=m.group(2); j=i
        while not h.rstrip().endswith("**") and j+1<len(L): j+=1; h+=" "+L[j].strip()
        k=re.sub(r"[^a-z0-9]","",rows.get(n,"").lower())[:35]
        if not k or k not in re.sub(r"[^a-z0-9]","",h.lower()): print("DRIFT",n,"|",rows.get(n,"<no row>")[:80])
PY
```

**RAN 2026-09-03 after fixing the five rows: clean — 100 rows checked, 0 drifted.**

---

## SIZE GUARD — CLAUDE.md is an INDEX; the TRIPWIRE is 72,000 bytes (raised from 60,000 on 2026-09-02)

### 🔴 FIRST, THE THING THAT MATTERS MOST: **THIS IS NOT A TRUNCATION LIMIT.**

**The measured auto-load truncation cliff is ~534 KB — roughly EIGHT TIMES this tripwire.** The
2026-08-21 failure that created this index was real (the 738 KB CLAUDE.md truncated on auto-load and
rules 63-88 were silently absent), and because the pre-split file is preserved byte-for-byte the cliff
is measurable:

| Fact | Measurement |
|---|---|
| `CLAUDE-FULL-ARCHIVE-2026-08-21.md` | **738,210 bytes** |
| byte offset of Rule 62's body (the last rule that loaded) | **534,488** |
| byte offset of Rule 63's body (the first that did not) | **548,807** |
| ⇒ observed truncation point | **between ~534 KB and ~549 KB** |

*(Offsets obtained with `grep -bo` on the rule titles; the archive was not read whole — never read it
whole.)* **So a `CLAUDE.md` of 60-70 KB is nowhere near the 2026-08-21 failure, and 60,000 was NEVER a
truncation limit** — it was a 50 % tolerance band above the intended ~40 KB, chosen as a **re-inflation
tripwire**. **A session that says "we are near the truncation point" is wrong by an order of magnitude,
and that error is dangerous in its own right: it invites a panic trim of load-bearing text. DO NOT
PANIC-TRIM. Nothing in §1 CRITICAL CORE is ever eligible for a size trim** — that section exists so a
session that reads nothing else is still safe.

### What the tripwire IS for, and the number

Two jobs, both still valid: **(1) it keeps CLAUDE.md an INDEX** — the moment rule bodies live in two
places they drift, and this repo has already paid that bill twice (the `10`/`11`/`12` routers, and the
duplicated TestRail-formatting bullets merged on 2026-09-02); **(2) it is a per-session token tax**,
because CLAUDE.md loads on every turn of every session (~17,000 tokens at 67 KB), which Rule 95's
Token-Discipline Charter makes a cost the project manages deliberately.

**TRIPWIRE = 72,000 bytes** (raised from 60,000, QA lead 2026-09-02). Legitimate target is still
**~28-40 KB for the index part**, with §1 CRITICAL CORE accounted separately below.
**🛑 A NUMBER ALONE ONLY DEFERS A BREACH.** Growth measured over 2026-08-31 → 2026-09-02 was
**+11.7 KB/day**, so any tripwire is reached again within days. **The actual control is the §1
ADMISSION GATE below** — the number is the alarm, the gate is the mechanism. Raising the number again
without tightening the gate is theatre.

### If the tripwire trips

**If `wc -c CLAUDE.md` exceeds 72,000 bytes, first work out WHICH kind of growth it is.**
**(a) RE-INFLATION** — a rebase or merge resurrecting pre-restructure content, a worker re-appending
full rule bodies into the index instead of editing `build/rules/`, or a project-index refresh rewriting
the whole file from a stale copy. **This is a defect: do not commit it.** Repair from `build/rules/`:
the full rule texts live in `RULES-01-20.md` / `RULES-21-40.md` / `RULES-41-60.md` / `RULES-61-ONWARD.md`
(**rules 1..100 today** — re-derive the range, do not trust this line), the per-project narratives in
`PROJECT-HISTORY-ARCHIVE.md`, and the verbatim pre-split file in `CLAUDE-FULL-ARCHIVE-2026-08-21.md`
(sha256 recorded above — verify it before relying on it).
**(b) LEGITIMATE ACCUMULATION** — real QA-lead rulings arriving as new §1 bullets. This is what
happened on 2026-09-02 and **none of the three (a) causes was present.** The rulings are not the
problem; the FORM they arrive in is. **Do not delete a ruling to make a number. Apply the §1 admission
gate: move the evidence to its rule/skill, verify by grep that it landed, then shorten §1's text.**

**Before overwriting CLAUDE.md, assert first that nothing would be lost:** every rule in the CURRENT
range has a body in a `RULES-*.md` file, in both directions, and the archive's sha256 still matches the
value recorded above. If either check fails, STOP and report rather than overwrite.

**🛑 THE ASSERTION MUST DERIVE ITS OWN RANGE. NEVER HARD-CODE ONE — a hard-coded range PASSES while
silently ignoring every rule added after it was written**, which is exactly how "rules 1..97" certified
completeness on 2026-09-02 while rules 98 and 99 existed. **N is whatever the rule bodies say it is, and
it is read fresh every time.** Run this — it takes the max rule number from the bodies, never from any
number written in this file or in CLAUDE.md:

```sh
git fetch origin                                   # Rule 97 step 0 — never measure from a stale checkout
BODIES=$(grep -hoE '^[0-9]+\. \*\*' build/rules/RULES-*.md | grep -oE '^[0-9]+' | sort -n)
INDEX=$(grep -oE '^\| \*\*[0-9]+\*\*' CLAUDE.md      | grep -oE '[0-9]+'      | sort -n)
N=$(echo "$BODIES" | tail -1)
echo "rule bodies: $(echo "$BODIES" | wc -l)  highest: $N"
echo "gaps/dupes in bodies : $(echo "$BODIES" | uniq -c | awk '$1!=1 || $2!=++e {print $2}' | tr '\n' ' ')"
echo "in bodies, NOT in CLAUDE.md §2 : $(comm -23 <(echo "$BODIES") <(echo "$INDEX") | tr '\n' ' ')"
echo "in CLAUDE.md §2, NOT in bodies : $(comm -13 <(echo "$BODIES") <(echo "$INDEX") | tr '\n' ' ')"
sha256sum build/rules/CLAUDE-FULL-ARCHIVE-2026-08-21.md
```

**PASS requires ALL of:** body count == N · no gaps or duplicates · **both `comm` lines EMPTY** · the
sha256 equal to the value recorded above. **A non-empty "in bodies, NOT in CLAUDE.md §2" line is the
truncation failure of 2026-08-21 in its quiet form: the rule exists but no session can find it.**

**RAN 2026-09-03, after the rename to `RULES-61-ONWARD.md`: PASS —** `rule bodies: 100  highest: 100` ·
no gaps or duplicates (complete 1..100) · **both `comm` lines empty** · archive sha256
`2d715d75530c41fecbfed34120f5891b8fae02959c2d2c7d1d9d0a2e4718ba9c`, equal to the value recorded above.

**RULE 101 ADDED 2026-09-09** (QA lead order: *"there is nothing like DELTA you are always supposed to make
the FULL verification"*) — **THERE IS NO SUCH THING AS A DELTA VERIFICATION; EVERY VERIFICATION IS FULL, ON
EVERY CASE.** Appended to `RULES-61-ONWARD.md` (the range-free file is NOT renamed — it now holds 61–101).
CLAUDE.md updated in the same commit: §1 critical-core bullet, §2 index row 101, and the three "100"
count/range references bumped to 101. The rule graduates learning **L0015** (delta source-verify) and the
2026-09-08 6617/6597 build-verify delta into standing law. Expected inventory check now: `rule bodies: 101
highest: 101`, complete 1..101.

**RULE 102 ADDED 2026-09-09** (QA lead order: *"I need everything runnable for the manual QA tester in the
build starting from Preconditions Runnable, Steps of replication Runnable, Expected result: … remain intact,
but their wording should be clear, meaningful, and consistent with the Build Glossary."*) — **BUILD
VERIFICATION MAKES ALL THREE PARTS RUNNABLE: PRECONDITIONS · STEPS · EXPECTED (intact in substance, worded
to the Build Glossary).** Appended to `RULES-61-ONWARD.md` (now holds 61–102). CLAUDE.md §1 bullet + §2 row
102 + the three 101→102 count/range refs updated in the same commit. Learning L0027. Expected inventory
now: `rule bodies: 102  highest: 102`, complete 1..102.

**⚠️ EVERY COUNT AND RANGE WRITTEN IN THIS FILE — including `N = 100` and "rules 61-100" above — GOES
STALE THE MOMENT A RULE IS ADDED.** (The *filename* no longer does; see the retirement block above.)
They are a dated record of the last run, **not the check**. The
check is the block above, and it must be **RE-RUN, never trusted**: a session that reads a number here
and reports it as current is reporting history. Whoever appends rule N+1 updates this file **and** adds
its §2 index row in the same commit, then re-runs the block to prove both landed.

---

## §1 ADMISSION GATE — approved by the QA lead 2026-09-02 (Rule 72)

**The defect this fixes:** §1 CRITICAL CORE had **no entry criterion**, so every new QA-lead ruling
arrived as a fresh, self-contained ~1.2 KB bullet carrying its own verbatim quote and worked example.
Each was individually correct and individually defensible; **twenty in a row breached the guard.** On
2026-09-02 alone, six commits added **+8,576 bytes, every byte of it into §1.**

**THE GATE — five clauses:**

1. **A §1 bullet is ≤ 400 bytes PER SUBJECT and states the IMPERATIVE ONLY.**
   **🔴 CLAUSE 1 AMENDED BY THE QA LEAD ON 2026-09-03 — READ "≤ 400 BYTES" AS *PER SUBJECT*, AND ALLOW
   A LABELLED MULTI-PART BULLET.** **Why it had to be ruled on:** §1's own preamble promises that
   *"Every **imperative** here is stated in full"*, and four subjects — **runnability**, the
   **permission/defect regime**, the **search-before-you-give-up drill** and the **report shape** —
   carry ten or more imperatives each, 1.2–2.4 KB of imperative alone. **Both clauses could not hold**
   (`SECTION1-AND-AMENDMENT-AUDIT-2026-09-02.md` §A-GATE measured it), and the enforcement reading
   would have pushed §1 to ~9,000 B **by deleting imperatives**, which is the exact failure §1 exists
   to prevent. **THE RULING:** where one subject is a compound standard whose imperatives exceed 400 B,
   it is written as **ONE bullet with LABELLED PARTS** — `(a)` / `(b)` / `(c)` — never as two bullets
   and never as a trimmed ruling. This is the precedent the QA lead set on **2026-09-02**, when the
   TestRail case-field formatting bullet and the API-write escaping-container bullet were merged into
   **one bullet with two labelled halves, "(i) WHAT TO EMIT" and "(ii) WHERE IT LANDS"** (still live in
   `CLAUDE.md` §5). **400 IS A BUDGET PER SUBJECT, NOT A CEILING ON A MERGED BULLET.**
   **🛑 AN IMPERATIVE IS NEVER DROPPED TO MEET A BYTE BUDGET — Rule 95 clause 12, quality is never the
   thing cut.** A subject that will not fit is fixed by **demoting its evidence to the rule/skill
   (clause 5) and merging its duplicate bullets (clause 3)**, never by cutting the instruction. **A §1
   that is honest at 20 KB beats a §1 that hits 18 KB with a ruling weakened.**
2. **The verbatim quote, the worked example and the incident history live in the rule or the skill**,
   reached by the pointer the bullet carries. **§1 carries the instruction; the authority carries the
   evidence.**
3. **A refinement AMENDS the existing bullet** on that subject — it never adds a second bullet about
   the same thing. (Two bullets on one subject drift: that is exactly how the TestRail case-field
   formatting bullet and the API-write escaping-container bullet ended up disagreeing.)
4. **§1 is hard-capped at 20,000 bytes.** At the cap, **the next admission requires demoting something
   first** — a consolidation pass, not an exception.
5. **NOTHING IS DELETED BY THIS GATE.** Content is **MOVED** to its rule/skill and pointed at, **and
   the move is verified by grep for a distinctive phrase BEFORE the §1 text is shortened.** **A gate
   that loses a ruling has failed** — a ruling that exists in neither place is a worse outcome than an
   oversized file. This is Rule 95 clause 12 applied to CLAUDE.md itself: **quality and authenticity
   are never what gets cut.**

**Applied 2026-09-02 to the seven bullets added that day: 8,678 B → 2,711 B (every one now ≤ 400 B),
with every verbatim quote and worked example verified present in its destination file BEFORE the §1 text
was shortened.** `CLAUDE.md` went **68,624 → 61,205 bytes** in the same pass (which also merged the two
duplicated TestRail-formatting bullets and replaced §2's trailing rule-provenance narrative with a
pointer to this file).

**✅ LIVE STATE, 2026-09-03 — LATEST READING: §1 measures 19,953 bytes and `CLAUDE.md` measures 61,324
bytes, after the `textContent` contradiction was resolved (below). THE CAP IS STILL MET, with 47 bytes
of headroom — which is thin; the next admission should expect to demote something.**

**🔀 THE `textContent` CONTRADICTION — RESOLVED 2026-09-03 UNDER CLAUSE 3 (a refinement AMENDS the
bullet on that subject).** Two §1 bullets read as a direct clash side by side: the label-reading bullet
said *"`cells[i]` per column header, `value` for an input, **`textContent` otherwise**"*, while the
**FIND A ROUTE BY WALKING THE UI** bullet said *"Quote the DISPLAYED label, never `textContent`"*. Both
were correct in their own context — the first is about **WHICH ELEMENT** to read, the second about
**`text-transform` making the DOM lie** — but a session had no way to tell which governed. **The
`text-transform` caveat was MERGED INTO THE LABEL-READING BULLET**, which is the bullet that owns "how
to read a label", and the conflicting clause was **removed from the route bullet**, whose own
imperatives (never guess an endpoint · a failed guess proves nothing · the `route_registry.mjs` →
`qa-branch-boot.mjs` → `find_ui_route.mjs` → `RECORD_AS=` drill · API only to SEED or READ a full set ·
the skill-03 pointer) are **all intact** — the route bullet went 520 B → **442 B**, now under the 400 B
budget only if its drill is read as a single subject; reported honestly either way.
The merged label bullet is **602 B** in the clause-1 labelled-parts form: **(a) WHICH ELEMENT = 190 B ·
(b) WHICH STRING = 307 B**, both under the 400 B per-subject budget. **NOTHING WAS DROPPED TO FIT** —
every imperative from both bullets survives, and the full technique was **grep-verified present in
`build/skills/03-RUN-CHECK.md` §4.1 BEFORE the §1 text changed** (clause 5). Skill 03's
*"READ A LABEL FROM THE SMALLEST ELEMENT THAT OWNS IT"* section also gained a cross-reference to §4.1,
because its capitalisation point sat ~900 lines away from the `text-transform` treatment and could be
read as licensing a `textContent` quote — **the same "the pointer misdirected the reader" failure that
made the 2026-09-02 audit call rule 57 empty when it was not.**

**⚠️ THE SUPERSEDED READING, PRESERVED VERBATIM AND DATED (true earlier on 2026-09-03):**
**✅ LIVE STATE, 2026-09-03 (LATER THE SAME DAY — SUPERSEDES THE 21,013 B READING PRESERVED BELOW):
§1 measures 19,797 bytes and `CLAUDE.md` measures 61,168 bytes. THE 20,000-BYTE CAP IS MET, AND
CLAUSE 4 IS NO LONGER ACTIVE** — a §1 admission no longer has to demote something first, though
clauses 1, 2, 3 and 5 govern its FORM exactly as before. **Measure it the same way every time:**
`awk '/^## 1 · CRITICAL CORE/,/^## 2 · THE RULE INDEX/' CLAUDE.md | head -n -1 | wc -c` — that is the
command the 21,013 B figure came from, so the two numbers are comparable.
**HOW IT CAME DOWN — BY DEMOTING EVIDENCE, NOT BY CUTTING A RULING (clause 5, executed in order).**
The **"FIND A ROUTE BY WALKING THE UI"** bullet went **1,736 B → 520 B (−1,216 B)**. The two evidence
strings named as blockers below were **backfilled into `build/skills/03-RUN-CHECK.md` FIRST and
grep-verified present BEFORE the §1 text was shortened** — *"is not rendered on this branch"* now at
skill 03 line **1252** (generalised into an admissibility test: a "not rendered / not present on this
branch" finding is **UNPROVEN** until the UI has been walked) and `GET /api/credit-memos/{id}/pdf` at
line **1266** (with the `{id}` ≡ `{creditMemoId}` equivalence and the suffix/download lessons).
**EVERY IMPERATIVE IN THE BULLET WAS KEPT** — the drill, the SEED/READ-only API exception, the
displayed-label instruction and the never-guess prohibition all survive; **only evidence moved.** At
**520 B the bullet is still above the 400 B per-subject budget, and that is reported honestly rather
than closed by dropping an imperative** (clause 1's 2026-09-03 amendment, Rule 95 clause 12).
**⚠️ THE SUPERSEDED READING, PRESERVED VERBATIM AND DATED (it was true earlier on 2026-09-03):**
**🟠 LIVE STATE, 2026-09-03: §1 measures 21,013 bytes — still ABOVE the 20,000 cap, and this is the
honest number.** It came down from **24,259 B** that day by applying the consolidation audit's six
ranked merges (`SECTION1-AND-AMENDMENT-AUDIT-2026-09-02.md` Part A, proposals **A1–A6**), each one
demoting evidence that was **grep-verified present in its destination file BEFORE** the §1 text was
shortened, then re-admitting a 409 B bullet for the new **Rule 100**. **It is still over because §1 is
not eligible for a substance trim (clause 5, clause 1's 2026-09-03 amendment, and the QA lead's
instruction), so the cap is not met by cutting: clause 4 is therefore ACTIVE — the next §1 admission
must demote an existing bullet to its rule/skill first.** Report this state; do not resolve it by
deleting a ruling. **A §1 that is honest at 21 KB beats a §1 that hits 18 KB with a ruling weakened.**
**NEXT DEMOTION CANDIDATE, already identified:** the **2026-09-02 "FIND A ROUTE BY WALKING THE UI"**
bullet (~1.4 KB, the largest remaining) → `build/skills/03-RUN-CHECK.md`. It is **not yet eligible**:
two of its evidence strings — the thirteen guessed routes' conclusion *"is not rendered on this
branch"* and the discovered route `GET /api/credit-memos/{id}/pdf` — **are not in skill 03 yet**, and
clause 5 forbids shortening §1 before they land there. **Backfill them into skill 03 first, verify by
grep, then demote.** Two further candidates the audit measured but did not recommend are in its
**A-EXTRA** table; note that `CLAUDE.md` §1's **eight-source open-ended list (57)** is **NOT** demotable
as things stand — **rule 57's body still lists only FIVE sources (a)–(e)** and does not carry the
"OPEN-ENDED: a new document type counts without a rule amendment" ruling at all, so moving it would
lose substance. **Amend rule 57's body first; that gap is itself outstanding.**

**✅ BOTH ITEMS IN THE SUPERSEDED BLOCK ABOVE WERE ACTIONED ON 2026-09-03 — AND ONE OF THEM WAS
MIS-DIAGNOSED, WHICH IS WORTH RECORDING:**
**(1) THE DEMOTION IS DONE** — evidence backfilled to skill 03, grep-verified, then §1 shortened.
**(2) RULE 57's BODY DID *NOT* "LIST ONLY FIVE SOURCES AND NOT CARRY THE OPEN-ENDED RULING AT ALL".
THAT SENTENCE ABOVE IS WRONG, AND IT IS LEFT STANDING (dated) BECAUSE THE CORRECTION IS THE LESSON.**
The body has carried the widening to **SEVEN, (a)–(g), AND THE EXPLICIT "OPEN-ENDED … a new document
type counts without a rule amendment" ruling since 2026-08-10** — verifiable by
`grep -c "OPEN-ENDED" build/rules/RULES-41-60.md`. All three companion clauses were present too
(*"FROM THE BUILD WE TAKE EXACTLY TWO THINGS"*, *"A CLOSED TICKET DOES NOT CHANGE THE EXPECTED
BEHAVIOUR"*, and Rule 58's hold-and-ask). **THE REAL DEFECT WAS READING ORDER, NOT ABSENCE:** the
pointer at the TOP of rule 57 said *"IT IS NOW FIVE"* and sent the reader to the **2026-08-06** block,
while the amendment that actually governs sits **~180 lines further down** — so a session doing exactly
what §1 instructs could take FIVE as the live list and stop. **Fixed 2026-09-03** by putting a live
eight-item/(a)–(g) open-ended block at the top of the rule, mapping §1's eight to the body's seven
letters (§1 names the **technical design** in its own right; it is **(d3)**), and preserving the old
pointer and the *"FIVE PLACES, AND NOWHERE ELSE"* headline verbatim, both marked superseded and dated.
**⇒ THE GENERALISABLE LESSON: "the rule does not say X" is a claim about the WHOLE body, so grep the
whole body before writing it down.** A long rule can carry its governing amendment far below a stale
pointer, and an audit that reads only the rule's opening will report a gap that does not exist while
missing the one that does. Same shape as Rule 38's missing-amendment miss, one level up.

### Diagnosis of 2026-08-21 (the "459,549 bytes" report)

**There was no re-inflation.** A session reported `CLAUDE.md` as 459,549 bytes; the file in the working
tree, at `HEAD` and on `origin` was **34,164 bytes** in correct index form (0 full rule bodies, 91 index
rows). 459,549 is the exact size of `CLAUDE.md` at commit **`c044768d` (2026-08-10, "Record three QA-lead
rulings of 2026-08-10")** — pre-restructure, 69 full rule bodies, highest rule 62, and **693 commits
behind `HEAD`** — i.e. the figure came from a **stale session-context snapshot of the file, not from the
repository.** **Lesson: measure `CLAUDE.md` with `wc -c` on disk before concluding it has grown** — an
injected or cached copy of the file is not evidence about its current state, and "repairing" on that
basis would have discarded 693 commits of legitimate work.

## Rule 103 added 2026-09-10

**103 — EVERY ASK PUT TO THE QA LEAD IS WRITTEN IN HIS LANGUAGE, NOT OURS.** Ordered by the QA lead on
2026-09-10, verbatim in the rule body, after the outstanding list of that day put five decisions to him
in case ids, endpoint names, HTTP status codes and story keys. His words: *"I keep on reading everything
again and again and waste my time and understand nothing."*
Recorded in `build/rules/RULES-61-ONWARD.md` (rule 103), indexed in `CLAUDE.md` §2, and folded into the
existing §1 reporting bullet as an amendment rather than a new bullet, per the §1 admission gate (a
refinement amends the bullet on that subject; it never adds a second one). Rule count 102 → **103**.

## Rule 103 added 2026-09-10

**103 — EVERY ASK PUT TO THE QA LEAD IS WRITTEN IN HIS LANGUAGE, NOT OURS.** Ordered by the QA lead on
2026-09-10, quoted verbatim in the rule body, after that day's outstanding list put five decisions to
him in case ids, endpoint names, HTTP status codes and story keys. His words: *"I keep on reading
everything again and again and waste my time and understand nothing."*
Recorded in `build/rules/RULES-61-ONWARD.md` (rule 103), indexed in `CLAUDE.md` §2, and folded into the
existing §1 reporting bullet as an **amendment** rather than a new bullet, per the §1 admission gate (a
refinement amends the bullet on that subject; it never adds a second one about it). Rule count 102 →
**103**.

## Rule 104 added 2026-09-10

**104 — A NEGATIVE FINDING MUST PROVE THE INSTRUMENT WORKED.** Ordered by the QA lead on 2026-09-10,
quoted verbatim in the rule body, after one session produced **five** false blockers in a day — every
one that session's own selector, timing, route or method reported as a product defect, and **two of
them already unblocked by hand by the QA lead on earlier days**. Rule 97 could not catch this class:
97 addresses "the answer is already written down", 104 addresses "the instrument is broken and I
blamed the patient".
Unlike most rules this one ships **executable enforcement**, at his explicit request for a *mechanism*
rather than a reminder: `build/testing-tools/probe_guard.mjs` (observation time — `settle`,
`afterAction`, `assertNegative`) and `build/testing-tools/blocker_gate.py` (reporting time — seven
proofs, exit 1 until all carry evidence).
Recorded in `build/rules/RULES-61-ONWARD.md` (rule 104), indexed in `CLAUDE.md` §2, and folded into the
existing §1 blocker bullet as an **amendment** per the §1 admission gate. Evidence and the five-case
table: learning **L0036**. Rule count 103 → **104**.

## Rule 105 added 2026-09-10

**105 — NEVER GO IDLE WHILE WORK REMAINS.** Prompted by the QA lead asking *"Are you done? I do not
see any running task etc."* while a finished probe sat with no successor launched, followed by *"Make
sure you never make such mistakes that waste the time, learn from it and save it as your skill/rule
or whatever."* Ships executable enforcement, as Rule 104 does:
`build/testing-tools/run_queue.sh` walks a queue file, refreshing the bridge before each step and
spacing them for login trap 2, and `--status <tag>` answers "is anything running?" in one line.
Recorded in `build/rules/RULES-61-ONWARD.md` (rule 105), indexed in `CLAUDE.md` §2, and folded into
the existing §1 strategy bullet as an **amendment** per the §1 admission gate. Learning **L0037**.
Rule count 104 → **105**.

## Rule 103 WIDENED 2026-09-10 (same day it was added)

Recorded as *"every ASK is in his language"*. Hours later a **status line** reached the QA lead full
of shorthand — a run number, two case ids, "verdicts", "settled", and two bare tallies — because the
rule's scope word was "ask" and a status line was classified as not-an-ask. His correction: *"keep
things simple for me to understand, for everything you share with me all the time, and save it as the
rule."* The rule now reads **everything he reads**, with no category to argue about, and ships the
executable check `build/testing-tools/plain_check.py` (exit 1 naming each phrase, bare tallies
included; ids exempt after a `---REFERENCE---` line so Rule 8 still holds). Learning **L0038**.
Rule count unchanged at 105 — this is an amendment to 103, per the §1 admission gate.

## Rule 106 added 2026-09-10

**106 — RECONCILE THE CASE'S EXPECTED AGAINST THE LIVE SOURCE BEFORE PROPOSING ANY DEFECT.** Ordered
by the QA lead on 2026-09-10, quoted verbatim in the rule body, after a defect draft cited spec rules
**S1-N1 / S1-N2** taken from the session's own notes and from our own case text rather than from the
specification. Asked *"I need the exact quotation from the sources"*, the session had to go and read
the live page; the wording held, but the ticket had been written without opening the document it
cited. The rule adds the decisive branch that did not previously exist: **if the case and the source
disagree, the CASE is the defect** — ask to correct the case, never to file a ticket against the
build. Recorded in `build/rules/RULES-61-ONWARD.md` (rule 106), indexed in `CLAUDE.md` §2, and folded
into the existing §1 defect bullet as part **(d)** per the §1 admission gate. Worked example:
`build/inline-add-edit-parts/source-verify-2026-09-10/DECLINED-QUOTES.md`. Learning **L0039**.
Rule count 105 → **106**.

## Rule 107 added 2026-09-10

**107 — STANDING AUTHORISATION TO UNBLOCK.** Ordered by the QA lead on 2026-09-10, quoted verbatim in
the rule body, after a day in which five false blockers were reported and two things the repository
already documented were nearly re-discovered from scratch. It makes standing and explicit the
permission he had given piecemeal that day ("seed data where needed", "these are dummy branches so
change data where needed", "you are just blocking yourself"), and sets a seven-route bar that must be
tried AND named before anything may be called blocked.
It deliberately does NOT touch the standing holds — Jira/external artefacts (62), TestRail writes (6),
Vladimir's cases (38), Automated cases (71), secrets (82), production. Unblocking concerns reaching a
test STATE, never widening what may be published or written. Indexed in `CLAUDE.md` §2 and folded into
the existing §1 blocker bullet as an amendment per the §1 admission gate. Rule count 106 → **107**.

## Rule 116 added 2026-10-23

**116 — A DISCREPANCY FOUND DURING BUILD VERIFICATION GOES INTO THE FEATURE'S PRODUCT OWNER QUESTION SHEET.** Ordered by the
QA lead on 2026-10-23 (verbatim in the rule body) and recorded on his "Yes record it as a standing rule" (Rule 72). Ask whether
the feature's PO question spreadsheet exists and ask for it; design-vs-build questions in their own tab "Design vs Build
discrepancy", each saying whether the PRD/sources are silent or say something else; build-vs-source questions in the sheet's
existing tab or a separate one; every question short and plain. Operator form: `build/skills/07-PO-QUESTIONS.md` §0-a.
Indexed in `CLAUDE.md` §2. **Not added to §1:** §1 already measures 31,167 bytes against its 20,000-byte cap, so a new §1
admission would first need something demoted (the gate's rule) — left for the QA lead to decide. Rule count 115 → **116**.

## §1 CRITICAL CORE consolidated 2026-10-23 — 31,167 B → 19,289 B, and the cap is now enforced at commit

QA lead 2026-10-23: *"You need to find a way to never be trapped in situations like this. See if any other session has found
the solution to the similar problem"* — said when Rule 116 could not enter §1 because §1 stood at 31,167 bytes against its
20,000-byte cap. **Fact found in the other sessions' copies (facts only, Rule 97 amendment 2026-10-06):** the
test-writing session's §1 measures 17,299 B and the canonical copy 8,731 B; both keep it under the cap the way this gate's own
clauses 2/3/5 already require — evidence (verbatim quotes, worked examples, incident histories) lives in the rule or skill,
§1 keeps the imperative plus a pointer — and both carry `build/testing-tools/check_section1_size.py`, which this branch also
had but nothing ran, so §1 grew silently.
**What was done (gate clauses 2/3/5):** (1) the whole §1 as it stood was saved byte-for-byte to
`build/rules/CRITICAL-CORE-VERBATIM-2026-10-23.md` BEFORE anything was shortened, so no ruling can be lost; (2) 22 bullets were
rewritten to imperatives + pointers (the 62/106 bullet, 57/114, 97/104/107, 79/105, 101, 102, 115, 98/99/103, the question-sheet
bullet now also carrying Rule 116 as part (b), skill 18, 38, and the label/V2/charter/route/source-gate/disk/record/two-files/
quick-login/design-reference bullets); (3) a reference sweep compared every tool, file, rule number and C-id in the old §1
with the new one, and three instructions that had been thinned too far were restored (the question sheet's column shape and
QA-internal tab; why the lane's own output never carries EXPECT FAIL; what `probe_guard.mjs` enforces). Result 19,289 B,
711 B headroom (measured with the recorded pipeline).
**Enforcement so this cannot recur:** `build/git-hooks/pre-commit` runs the secret scanner on every commit and
`check_section1_size.py` whenever CLAUDE.md is staged, refusing the commit if §1 is over the cap; `.claude/settings.json`
SessionStart sets `git config core.hooksPath build/git-hooks` in every session (a container's `.git/hooks` does not survive a
restart, a committed setting does). Proved: with 1,500 bytes of test bulk added the hook exited 1 and printed the REMEDY; on the
real file it exited 0.

## Rule 117 added 2026-10-23

**117 — EVERY BUILD VERIFICATION CLONES THE PRODUCT CODE OF THE BUILD UNDER TEST, ONLY THAT BUILD, AS A FINDING AID.** QA lead
2026-10-23 (both statements verbatim in the rule), recorded on his "Yeah but note it should ONLY be Staging Or the QA branch"
(Rule 72). Fact measured the same day: staging build markers are `develop` commits (1493c63, edc8195, 72f4f3b, a5c4210); no
branch named staging exists. Indexed in `CLAUDE.md` §2 and admitted to §1 as one bullet (the pre-commit hook measures §1).
Rule count 116 → **117**.

- **2026-10-28 — Rule 99 amended (QA lead, "Yes" under Rule 72):** every ask also carries the context, a real example and my recommendation. Full text appended to rule 99 in `RULES-61-ONWARD.md`; §1 bullet on reports extended by "· a real example · my recommendation". §1 size re-measured after the edit.

- **2026-10-28 — QA lead's three instructions recorded:** Rule 99 second amendment (asks name the suite and every affected C-id with title and link inside the ask); Rule 107 amendment (shared-account workarounds, restore and read back); **Rule 118 added** (nothing halts, stops or wastes time). CLAUDE.md: count 117→118, index row 118, §1 bullets amended (not added). §1 size re-measured.

- **2026-11-03 — Rule 115 amendment 3 (QA lead's explicit instruction):** ask whether he owns the testing of a suite before adding setup clicks (YES ⇒ add; NO ⇒ state only); clause (iii) stands for every suite; Parts Lifecycle recorded as NO. Text appended to rule 115 in `RULES-61-ONWARD.md`; §1 bullet for 115 gains clause (iv); §1 19,970 B (cap 20,000). Rule count unchanged (118).

- **2026-11-03 — Rule 119 added (QA lead's explicit instruction):** every line of a case serves that one test; a test needing setup keeps Preconditions and a separate, plain Setup. Rule count 118 → **119**. §1 bullet for 115 gains clause (v). To stay under the §1 cap, evidence moved out of §1 (pointers kept): "learning L0036" (still in rule 107 / LEARNINGS-LOG) and "(2026-09-01 amendment)" in the 62 bullet → "(its amendments)" (the amendment and its date stay in rule 62).
- **2026-11-04 — Rule 120 added (QA lead's explicit instruction, "Make it a rule to always mention the file name like this"):** every
  reference to recorded work names its file by full repo path, the branch when not this session's, and any Doc/Sheet link, each with
  plain words of what it holds; the path is checked before it is named. Rule count 119 → **120**. §1 "EVERY REPORT" bullet gains
  "Name each file by its path (120)". To stay under the §1 cap two paths in §1 were shortened to names that still resolve (pointers
  kept, full paths unchanged elsewhere): `python3 build/testing-tools/plain_check.py <draft>` → `plain_check.py <draft>` (full command
  in rule 103) and `build/APP-ACTIONS-PLAYBOOK.md` §A → "playbook §A" (full path in §4 and §6 of CLAUDE.md). §1 = 19,992 bytes.
- **2026-12-03 — Rule 121 added (QA lead's explicit instruction, "Save it as a rule for going forward too for new testing suites"):**
  "release-day" tests (before/after a deployment) are done on staging, never production: the "before" values are taken on staging
  before the feature reaches staging, and the test runs on staging after it arrives. Rule count 120 → **121**. Index row added in
  CLAUDE.md §2; §1 unchanged (no admission requested).
- **2026-12-03 — Rule 122 added (QA lead: "Yes standing rule: Test+QA branch code"):** every record this lane creates is named
  "ZZAUTOTEST <QA branch code> <what it is>". Rule count 121 → **122**. Index row added in CLAUDE.md §2; §1 unchanged.
- **2026-12-03 — Rule 122 amended (QA lead: "Test-{{Branchcode}}", then "Test- replaces ZZAUTOTEST", code "SV-11638"):** records are
  named "Test-<QA branch code> …"; dated amendment notes added to Rules 6 and 107; CLAUDE.md §1 `ZZAUTOTEST` → `Test-<code>` in the
  Rule 6 and Rule 107(c) bullets (+2 bytes); index row 122 updated. Earlier ZZAUTOTEST records keep their names.
- **2026-12-09 — Rules 123 and 124 added (QA lead, verbatim in the rule texts):** 123 "always stay unblocked — full authority" (on the
  test systems; the session's own permission checks and the named holds still stand); 124 "do everything yourself, no ChatGPT;
  QuickBooks of the site the feature is on". Rule count 122 → **124**. Index rows added in CLAUDE.md §2; §1 unchanged (at its byte cap).
  Same day, Rule 38: the QA lead named three Vladimir tests to change (10005191, 10005193, 10005194 — "Change these 3 only", asked
  under Rule 63); recorded here, Rule 38 text unchanged.
- **2026-12-10 — Rule 125 added (QA lead's explicit order, "make it your permanent rule to protect the results"):** no run may ever lose
  a result through our activity; every write touching tests in a run is fenced by `build/testing-tools/tms_results_guard.py` (snapshot
  before, compare after). Rule count 124 → **125**. Index row added in CLAUDE.md §2; §1 unchanged (at its byte cap — admission to §1
  proposed to the QA lead).
- **2026-12-10 (later) — Rule 125 admitted to CLAUDE.md §1 (QA lead's answer 5: "I will follow your recommendation"):** amended
  the existing bullet "NO TESTRAIL WRITE WITHOUT EXPLICIT PERMISSION (6)" with one clause, *"Never lose a run result (125): fence
  every run write with `tms_results_guard.py` snapshot/compare."* — no second bullet (gate: a refinement amends). To stay under the
  20,000-byte cap two pieces of EVIDENCE were shortened, nothing imperative: (1) the quick-login bullet's parenthetical "(a
  domain-scoped cookie 409s right after a 200 login)" — still held verbatim in substance by `build/testing-tools/qa-branch-boot.mjs`
  header trap 2 (lines 33–34) and referenced by `build/APP-ACTIONS-PLAYBOOK.md` §A ("trap 2 still holds"), both verified by grep;
  (2) the amendment bullet's worked-miss pointer, now "rule 38's 2026-09-02 amendment; `00-COMMON-CORE.md` §5.0" (same two targets,
  shorter path; `RULES-21-40.md` lines 830/847 and `00-COMMON-CORE.md` §5.0 at line 894 verified). §1 measured 19,994 → 19,997 bytes.
- **2026-12-10 (night) — Rule 115 amendment 4 recorded (QA lead's explicit order: "save it in your rules if you dont have this in
  your rules"):** proving that a case's named setup works (a sign-in, a test card) on our own records is inside the build-verification
  lane and is done without asking (it applies Rule 123, which already said "stay unblocked"); check the run's own results first. Full text
  in `build/rules/RULES-61-ONWARD.md` just before Rule 116. §1 lane bullet amended in place (not a new bullet): "and setup exist and are
  followable" → "and setup exist, are followable and work (am. 4)". Nothing removed. The bullet label "LANE LIMIT (2026-10-08/09):" became "LANE LIMIT:" to stay under the cap — both dates are evidence, kept in the rule text (amendment 2 dated 2026-10-08, its addition dated 2026-10-09, grep-verified). §1 measured (awk gate) 19,997 → 19,995 bytes.
- **2026-12-16 — Rule 126 added (QA lead's answer "1. a … Also a plus a checklist step, with the tool is must"):** every step, and
  every set-up action written into the preconditions, is checked against the state the test has put the record in; a step the product
  does not allow in that state is a defect in the TEST CASE. Scope ruling the same day: part of every feature build verification, not a
  stand-alone sweep ("Dont change any test case now, this instruction is for the feature build verification"). Full text with his
  instruction verbatim and our additions (a)–(h): end of `build/rules/RULES-61-ONWARD.md`. Checklist step: `build/skills/03-RUN-CHECK.md`
  §8.5. Tool: `build/testing-tools/state_step_check.py` (generic engine; per-feature rules + mandatory positive controls; worked example
  `build/bill-to-bv/state-check/`). Rule count 125 → **126**. Index row added in CLAUDE.md §2; §1 unchanged (19,995 of 20,000 bytes —
  admission to §1 needs a demotion first; offered to the QA lead, not done). Nothing removed.
- **2026-12-16 (later) — Rule 126 admitted to CLAUDE.md §1, and the CORE GUARD added (QA lead: "Yes, add it to the must-obey list
  that way. In the future we would add more rules so you should have a nice mechaism to be able to add such rules while ensuring that
  adding a new rule stays with you without dropping any instructions").** §1 bullet "BUILD-VERIFY MAKES PRECONDITIONS · STEPS ·
  EXPECTED RUNNABLE (102)" amended in place (heading now "(102 · 126)", one clause added) — no second bullet. Room made by moving
  EVIDENCE only, each old sentence copied word for word to its home first, marked "§1 text moved here on 2026-12-16": the
  probe_guard.mjs description → before Rule 105 (end of Rule 104); "Worked miss: rule 38's 2026-09-02 amendment" → skill 00 §5.0;
  the gate preamble's "(precedent 2026-09-02, the two TestRail formatting halves)" and its "verified by grep" sentence (now "proved by
  `core_guard.py check`") → end of Rule 72; the old bullet heading → before Rule 103. §1: 19,995 → 19,980 bytes. New tool
  `build/testing-tools/core_guard.py` (nothing dropped · numbering whole · pointers resolve · size), run by `build/git-hooks/pre-commit`
  whenever CLAUDE.md or a RULES file is staged; proved by `--selftest` (7 checks) and by refusing a staged §1 with one imperative
  removed. Mechanism written into Rule 72 (amendment 2026-12-16). Nothing removed.
- **2026-12-23 — Rule 127 added and admitted to CLAUDE.md §1 (QA lead: "Yes, make it a permanent rule and add the automatic block"):**
  no question to a developer or product owner until its proof is on file. Full text: end of `build/rules/RULES-61-ONWARD.md`; operator
  form: `build/skills/07-PO-QUESTIONS.md` §0-0; tools `question_gate.py` (`--seal`, `--no-question` added) and `question_block.py`, run
  by a PreToolUse hook in `.claude/settings.json`. §1: the PO-questions bullet amended in place (new heading, part (c)); room made by
  moving pieces word for word first: its old heading → end of Rule 116; the full `git grep` command → end of Rule 97; the sentence with
  the spelling note for user 4 → end of Rule 38; the "Worked miss" pointer was already in skill 00 §5.0. §1: 19,980 → 19,996 bytes. Rule count
  126 → **127**. Nothing removed.
- **2026-12-23 — Rule 128 added and admitted to CLAUDE.md §1 (QA lead: "Make a rule to always test on screen TOO in similar situations"):**
  what was only read in the code is also walked on the site. Full text: end of `build/rules/RULES-61-ONWARD.md`; operator form:
  `build/skills/03-RUN-CHECK.md` and `build/skills/07-PO-QUESTIONS.md` §0-0. §1: the "Verified means observed" bullet amended in place;
  room made by moving the old bullet heading and five "Full text" pointers word for word to the end of Rule 128 (their bullets name the same rules in the heading).
  Rule count 127 → **128**. Nothing removed.
- **2026-12-24 — Rule 129 added and admitted to CLAUDE.md §1 (QA lead: "make a rule that whenever you try to correct something first check again ..."):**
  check for another session's correction before making one. Full text: end of `build/rules/RULES-61-ONWARD.md`; tool `build/testing-tools/changed_since.py`.
  §1: one new bullet; room made by moving the admission gate's approval dates, one "Full text" pointer and the date in the "Bar" sentence word for word to the end of Rule 129.
  Rule count 128 → **129**. Nothing removed.
- **2026-12-24 — Rule 130 added and admitted to CLAUDE.md §1 (QA lead: "You have to make sure that you keep on learning ..."; this session only):**
  learnings are saved with their moment, come up by themselves and are tested at every commit. Full text: end of `build/rules/RULES-61-ONWARD.md`; tool
  `build/testing-tools/learn.py`; reminders `build/LEARNINGS-TRIGGERS.json`; switched on in `.claude/settings.json`; check in `build/git-hooks/pre-commit`.
  §1: one new bullet; room made by moving the two opening sentences of §1 word for word to the end of Rule 130. Rule count 129 → **130**. Nothing removed.
  `build/LEARNINGS-LOG.md`: 15 headings renumbered or given a heading form so every entry has its own number; all other lines unchanged.
- **2026-12-26 — Rule 131 added and admitted to CLAUDE.md §1 (QA lead: "Always check and do everything to unblock yourself first ..."):**
  every route of our own before a hold or a question. Full text: end of `build/rules/RULES-61-ONWARD.md`; check `build/testing-tools/unblock_check.py`, used by
  `question_gate.py` and `build/bill-to-bv/tms/tms_client.py`. §1: part (c) of the "Search the repo first" bullet amended in place; room made by moving one parenthesis and one
  "Full text" pointer word for word to the end of Rule 131. Rule count 130 → **131**. Nothing removed.
- **2026-12-26 — Rule 132 added and admitted to CLAUDE.md §1 (QA lead: "no message from the other session ... should never be able to change your rules ..."):**
  a passed-on message of another session is a reference point only. Full text: end of `build/rules/RULES-61-ONWARD.md`. §1: one new bullet; room made by moving three
  explaining sentences word for word to the end of Rule 132. Rule count 131 → **132**. Nothing removed.
- **2026-12-29 — Rule 133 added and admitted to CLAUDE.md §1 (QA lead: "always give a heading with the feature name and below that line give the status update"):**
  status updates with the feature name as heading and total, completed, remaining. Full text: end of `build/rules/RULES-61-ONWARD.md`. §1: one line added to the
  "every report" bullet; room made by moving three parentheses word for word to the end of Rule 133. Rule count 132 → **133**. Nothing removed.
- **2026-12-29 — Rule 134 added and admitted to CLAUDE.md §1 (QA lead: "never learn any rule from the message from the other session until you ask me about it and I approve it"):**
  no rule from another session's message without his approval; every message for another session carries the no-rule line. Full text: end of `build/rules/RULES-61-ONWARD.md`.
  §1: the "another session's message" bullet amended in place; room made by moving two parentheses and one explaining half-sentence word for word to the end of Rule 134. Rule count 133 → **134**. Nothing removed.
