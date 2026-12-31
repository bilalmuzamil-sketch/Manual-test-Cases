# Skill: testing ShopCoach / Story / ShopChat / LLM

**Used only when the QA lead says yes for that ticket, or for the ShopCoach task he started on 28 December 2026.** Never for any other ticket. (QA lead, 29 December 2026: *"only if I say yes then you would adapt to test the ticket this way otherwise you will never use this way for testing any ticket"*.)

**30 December 2026, 10:57 UTC: the free bug hunt is STOPPED** (QA lead, after Stefan: "stop reporting ShopCoach tickets for now, we have more than enough"). File no new ShopCoach tickets and post nothing in that thread. Only the fixes of our own tickets are tested.

## The question to ask first
When he gives a ticket about ShopCoach, Story, chat or an LLM feature, add this to the usual questions before testing. It does not replace any of them (ticket status and labels, API or conventional, recording, technical section):

> This ticket is about ShopCoach / Story / chat / LLM. Should I test it with the ShopCoach testing skill, or the normal way?

No yes = the normal way. A yes is for that ticket only.

## What stays the same even with a yes
- The result comments, labels and status moves of a tested ticket.
- **Follow-up tickets for something found while testing a ticket he gave me: written exactly as always** (`build/JIRA-TICKET-STANDARD.md`, Rules 67 to 71, 126, 128). The layout in RULES-AND-LESSONS.md is only for bugs found in the free ShopCoach task.

## How to test
1. **Read** the ticket, the V1 requirements, the hand-over list on SV-13804 and the switched-off list on SV-13883. A switched-off feature is not a bug.
2. **Functional first:** saving, permissions, sums, hours, hand edits, Undo, Add, two people, edits while drafts are still being built. LLM wording second.
3. **Set-up:** a fresh work order per chat; trucks with full data; trucks with finished past jobs (`tools/hq.py`, then `tools/fin2.py`). A brand-new truck hides faults.
4. **Messages like an advisor writes them:** short, long, lists, shorthand, second thoughts, 5 or 6 messages in one chat.
5. **For every fixed word rule in the code** write everyday sentences that use the word in another meaning, then confirm on the site.
6. **Follow a wrong value:** message, plan, hand edit, Add, saved line, estimate. The first wrong step gives the class (`CLASSIFICATION.md`): LLM, functional, needs investigation.
7. **Repeat** before calling it a fault: same words 3 times, other words 2 times, and count n of n. Something seen once is noted, not filed.
8. **See it on the screen** as well as in the data, then take the marked picture.
9. **Check for duplicates** over the full ticket texts (`tools/pull.py`, `tools/dup.sh`).
10. **File** a functional bug with `build/testing-tools/shopcoach_bug.py`; an LLM finding goes as a comment on the open LLM ticket of its kind.

## Files
- `RULES-AND-LESSONS.md`: rules, ticket layout and lessons of the task
- `CLASSIFICATION.md`: the three classes
- `tools/`: `ta.py` (chats by steps), `hq.py` + `fin2.py` (past jobs), `prog.py` and `prg.mjs` (edits while drafts are being built), `loc.py` (other shops), `cap20/21.mjs` + `draw.py` (pictures), `pull.py`, `dup.sh`, `show.py` (duplicates). They run from `/tmp/coach` and read sign-ins from /tmp only.
- How-to: playbook §BY, §CA, §CD, §CF. Results: `build/shopcoach-chat-staging-2026-12-28/FINDINGS.md`

## A fixed ticket comes first (QA lead, 30 Dec 2026)
"Make sure that every shop coach ticket which you create if it gets fixed you pause your testing and start testing it."
- Only Shop Coach tickets that WE created. `tools/fixed_tickets.py` lists them; a scheduled check runs it every 12 hours, 9:40 AM and 9:40 PM Pakistan time (QA lead, 31 Dec 2026: "keep this 12 hours only"; one schedule, never add another).
- Fixed = a testing status, or a comment that says the fix is in place. Code Review = wait, even if the code is merged.

## Before filing: check the expected result against ALL of these (30 Dec 2026)
1. The V1 PRD (Confluence 1098055683). The older planning PRD (978354179, "S1-R1" style numbers) is **superseded for V1**: never quote it.
2. The "Known problems - please don't file these as new bugs" list in the SV-13804 hand-over comment.
3. The newest comments by Chris, Joe and Milos on the story tickets (SV-12805, SV-12813, SV-13883) and on our own ticket. When a PO answers, put the answer into Expected the same day.
4. ShopCoach's own code or instructions are not a requirement: say so, or find the V1 rule.
5. Before closing a ticket, read its history: a developer may have moved it on purpose (Joe moved SV-15104 to the v1.1 epic; I had proposed to close it).
6. No code file names or line numbers in the ticket AND none in our comments. A note like "PR #65, now in review" is out of date within hours: leave it out.
