# ShopCoach defect classification (the QA lead's rules, 29 December 2026)

**SCOPE (QA lead, 29 Dec 2026): ShopCoach and ShopChat tickets only. Every other ticket is tested exactly as before; nothing here applies to them.**

The QA lead sent a full set of classification rules and asked if they help. They do. What changes for us:

**Three classes, not two.** A = LLM input/output. B = functional. C = needs investigation (we can't yet show which part went wrong). Never guess: with no proof it is C.
**How to decide:** follow the value through message -> plan -> hand edits -> what Add sends -> saved line -> estimate, and name the first step where it goes wrong. Wrong in the plan but saved as shown = A (unless a fixed rule in the code did it = B). Plan right, saved wrong = B. A hand correction that is not kept = B.
**Repeat check for A:** the original message 3 times, 2 other normal wordings, 1 fully explicit wording; note n of n. How often it happens never decides the class.
**Protected rules:** access, hidden prices, internal remarks reaching the customer, wrong billing, unapproved or unticked work added, typed values lost, duplicates, data loss. An LLM ticket touching one of these also names the risk, and we check whether the application should have stopped it. If a required safeguard is missing, that is its own B ticket.
**A test that fails because of the LLM is still a failed test.** Class and severity are separate.
**Existing Jira tickets:** propose a change of class, title or status to the QA lead first. New functional bugs are still filed straight away after the duplicate check.
**Kept from our own rules:** priority always Medium (severity goes in the report), no recording unless he asks, LLM examples go as a comment on the ticket of their kind.

## Titles and closing (QA lead, 29 December 2026)
- LLM tickets start with "LLM: ", functional ones with "Functional: " (then "Shop Coach: ..."). All 50 of ours are renamed (`rename-log.json`); new ones get it from `shopcoach_bug.py`.
- A ticket the rules make unnecessary is closed as Obsolete: move its examples to the ticket that stays, comment the reason, then close, then remove its parent.

## Groups (his list) and our open LLM tickets (11)
| Group | Tickets | Business risk |
|---|---|---|
| LLM-01 scope | SV-15215, 15276 | 15276: half the work and parts quoted |
| LLM-03 work not asked for | SV-15198, 15269 | wrong billing |
| LLM-04 duplicates | SV-15218 | wrong billing |
| LLM-05 quantities, fluids | SV-15149 | fluid missing from the estimate |
| LLM-09 customer wording | SV-15193, 15195 | 15195: internal text printed for the customer |
| LLM-10 approval or intent | SV-15190, 15216 | wrong billing, unapproved work |
| LLM-11 wrong refusal | SV-15262 | none on money |
| LLM-02, 06, 07, 08, 12 | none open | |

## Our 50 tickets now
- Functional, open (27): SV-15096, 15104, 15105, 15106, 15107, 15108, 15124, 15133, 15137, 15139, 15148, 15197, 15199, 15203, 15204, 15208, 15210, 15211, 15213, 15225, 15226, 15232, 15238, 15247, 15267, 15270, 15272. Passed: SV-15156.
- LLM, open (11): in the table above.
- Obsolete, reason on each, parent removed (11): SV-15151, 15200, 15201, 15219, 15231, 15237, 15249, 15268, 15274, and today 15150 (into 15193) and 15159 (into 15195).
- The three that needed investigation are settled, all functional:
  - SV-15107: our instructions to the AI say a part number is only copied from history or the work order, "null unless ..." (LineBuilderV2Assistant.php L4739), so a typed number can never be kept.
  - SV-15199: ShopCoach's own record says parts_removed = "Water pump gasket", but the part is still on the line (S2-76652, S2-76722). The order was received and lost.
  - SV-15232: when the line is changed as well, the removal is only passed on as words (LineReviser.php L1188) and the code adds the percentage again. 6 of 6. Comment and picture on the ticket, title changed.
- Kept open on purpose: SV-15276 (two of our own instructions contradict each other, half the parts are quoted) and SV-15262 (a basic request refused 8 of 15 times).
- Possible missing safeguard: the plan does not show the description before Add (noted on SV-15195).
