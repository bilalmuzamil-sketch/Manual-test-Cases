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

## Groups (his list) and our open LLM tickets
| Group | Tickets | Business risk |
|---|---|---|
| LLM-01 scope | SV-15215, 15276 | 15276: half the work and parts quoted |
| LLM-03 work not asked for | SV-15198, 15269 | wrong billing |
| LLM-04 duplicates | SV-15218 | wrong billing |
| LLM-05 quantities, fluids | SV-15149 | fluid missing from the estimate |
| LLM-07 follow-up | SV-15150, 15232 (class to be confirmed, see below) | 15232: customer still pays the older-truck time |
| LLM-09 customer wording | SV-15159, 15193, 15195 | 15159, 15195: internal text printed for the customer |
| LLM-10 approval or intent | SV-15190, 15216 | wrong billing, unapproved work |
| LLM-11 wrong refusal | SV-15262 | none on money |
| LLM-02, 06, 08, 12 | none open | |

## Review of our 40 open tickets (no Jira change made)
- 24 functional tickets stay functional: SV-15096, 15104, 15105, 15106, 15108, 15124, 15133, 15137, 15139, 15148, 15197, 15203, 15204, 15208, 15210, 15211, 15213, 15225, 15226, 15238, 15247, 15267, 15270, 15272.
- 13 LLM tickets stay LLM.
- 3 move to C until the first wrong step is shown:
  - SV-15107 (functional now): the part number is already empty in the plan; not shown whether the model left it out or our code dropped it.
  - SV-15199 (functional now): the reply says the gasket was removed and it was not; not shown whether the model skipped the removal or the code lost it.
  - SV-15232 (LLM now): the reply says the age add-on is removed and the hours stay; the add-on is calculated by our code, so the claim and the calculation disagree.
- Possible missing safeguard to check: the plan does not show the description before Add, only Details does (SV-15159, SV-15195).
