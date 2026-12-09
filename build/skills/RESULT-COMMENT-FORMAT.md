# Test result comment format (Rule 148, approved by the QA lead 9 Dec 2026)

Every result (Passed, Failed, Blocked, Retest) is written this way. It must be clear to a layman or a manual QA tester on one read.
Worked example posted on C723990 (run 66 item 333871, result 88442 with the Note, 11 screenshots) — the QA lead's words: "Perfect", then the Note was added at his instruction.

## Rules of the shape
1. **First line** = overall status + where and when. Failed: `Failed at Step(s) N (Screenshot(s) N).` Passed on a decision: `Passed on the QA lead's decision of <date>. Step(s) N failed (Screenshot(s) N).`
2. **First bullet** = the test TITLE's own claim, in its own words, with its verdict and screenshots.
3. **One bullet per expected-result line — none skipped.** `Step N:` uses the SAME N as the test's Steps section and Expected Results (read both live).
4. Each step bullet = the expected result simplified + `→ Verified/Passed (Screenshot N)` or `→ Failed (Screenshot N)` with what happened instead in a few words. A failure that was accepted still reads `→ Failed`, then `Accepted by the QA lead on <date>.`
5. Failed results also carry `Fails against:` (the source sentence quoted, which step) and `Ticket:` (link + live status, or "held") — Rules 135(8), 123, 141.
6. Layman words. Run `plain_check.py` first. **A sensitive finding is NEVER left out (4th amendment):** anything seen while testing that changes how the title or a step can be read (the title not holding literally, a hidden condition, the existing page doing the same) goes at the end under `Note:` with its own screenshots (numbering continues). Ask before posting: "did I see anything a reader of the title would want to know?"
7. **Every verdict has an annotated screenshot.** Banner starts `Screenshot N:`, file named `Screenshot-N-<what>.png`, attached in number order. `annotate_v2.py --scale 2` takes coordinates in image pixels (CSS × 2).
8. Post with `build/credit-terms/run66/tms_plain_result.py <item> <status> <comment.txt> <version> <pics in order>` (posts the text exactly; TMS cannot edit a result).

9. **Rule 149:** a finding outside the steps is its OWN result ("Extra check, not part of the test steps."), never only a Note. If the requirement contradicts itself, ask the QA lead first (both quotes, options, my recommendation). "Same as <existing page>" = the author's intent, quoted. A Passed result that rests on a reason says it in the first line: "Passed (…), because …".

## Extra check (Rule 149 — posted on C723990 as its own result)
```
Passed (tested on Staging, 9 Dec 2026), because the requirement says Credit Terms should work the same as Payment Methods, and it does. Extra check, not part of the test steps.
- A user with only "Settings" and "Finance" turned on ("App Settings" off) tries to open Credit Terms and sees "Access restricted" → Failed (Screenshots 9, 10)
- The same user tries to open Payment Methods and also sees "Access restricted", so both pages work the same way → Passed (Screenshot 11)
- The requirement says Credit Terms should have the "same behavior as Payment Methods" (Story 1, S1-N1), so this is how it should work → Passed (Screenshots 9, 10, 11)
```

## Passed (as posted on C723990)
```
Passed (tested on Staging, 9 Dec 2026).
- Title: with only Settings → Finance (no customer editing, no AP/AR access), "Move Customers" is greyed out with the reason → Verified/Passed (Screenshots 1, 2, 3, 4, 5)
- Step 1: on the Net 30 row, "Move Customers" is greyed out; "Make Default for New Customers" and "Deactivate" can be used → Verified/Passed (Screenshot 5)
- Step 2: hovering "Move Customers" shows "You need Customers → Create & Edit and View and Manage AP/AR Data to move customers." → Verified/Passed (Screenshot 5)
- Step 3: clicking "Move Customers" does nothing; no window opens → Verified/Passed (Screenshot 6)
- Step 4: pressing Escape should close the menu, but it stays open → Failed (Screenshot 7). Accepted by the QA lead on 7 Dec 2026, so the test is still Passed.
- Step 5: on a term with no customers, "Move Customers" is greyed out too → Verified/Passed (Screenshot 8)
- Step 6: there the hover shows the same permission reason, not "No customers are on this term" → Verified/Passed (Screenshot 8)

Note:
- If the user has only Settings and Finance and nothing else (App Settings turned off), Credit Terms shows "Access restricted". The existing Payment Methods page does the same. (Screenshots 9, 10, 11)
```

## Failed — two steps failed, not accepted (approved sample)
```
Failed at Steps 4 and 6 (Screenshots 7, 8).
- Title: <title claim> → Failed at Step 6 (Screenshot 8)
- Step 1: <expected, simplified> → Verified/Passed (Screenshot 5)
- Step 2: <expected, simplified> → Verified/Passed (Screenshot 5)
- Step 3: <expected, simplified> → Verified/Passed (Screenshot 6)
- Step 4: pressing Escape should close the menu, but it stays open → Failed (Screenshot 7)
- Step 5: <expected, simplified> → Verified/Passed (Screenshot 8)
- Step 6: the hover should show the permission reason, but it shows "No customers are on this term" → Failed (Screenshot 8)
- Fails against: <story, rule id>: "<source sentence>" (Step 4), and <story, rule id>: "<source sentence>" (Step 6)
- Ticket: <KEY> (<link>), status <live status>. Follow its status before re-testing Steps 4 and 6.
```

## Passed on the QA lead's decision — two steps failed, accepted (approved sample)
```
Passed on the QA lead's decision of <date>. Steps 4 and 6 failed (Screenshots 7, 8).
- Title: <title claim> → Failed at Step 6, accepted (Screenshot 8)
- Step 1 … Step 3, Step 5: → Verified/Passed (Screenshot N)  [each written out in full]
- Step 4: <expected>, but <what happens> → Failed (Screenshot 7). Accepted by the QA lead on <date>.
- Step 6: <expected>, but <what happens> → Failed (Screenshot 8). Accepted by the QA lead on <date>.
- Why it is Passed: the QA lead decided on <date> that these two differences are acceptable.
```
