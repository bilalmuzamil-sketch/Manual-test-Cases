# PO and Receiving: build verification, PAUSED by the QA lead

**PAUSED, 31 Dec 2026 (QA lead):** "no need to do anything about ... PO and Receiving until I ask you to resume with it". It is handed over to the other two QAs while the QA lead is on vacation (Slack channel C0D0N62PBKL). Do nothing here: no checks for a test site (the scheduled check is off), no test changes, no reminders. Resume only on the QA lead's word. The order below is suspended.

**31 Dec 2026.** Order of the QA lead: keep the 10 new tests, and ask him when the test site is available. Do not start before he says so.

- **The 10 tests:** C10008869 to C10008874 (section 10000237), C10008875 to C10008878 (section 10000238). Links: `https://tms.shopview.com/cases/<number>`. Requirement answers behind them: questions 137 and 138 on the requirement page.
- **Run 99, read live 31 Dec:** 1,621 tests, all without a result. 1,591 are marked "not available on the site yet", 30 are on hold (29 wait for a ticket that is not built, 1 is checked only through the outside connection). So the 10 are a part of a feature of which nothing is build verified.
- **Why it cannot start:** the stories SV-6941, SV-13716, SV-13717, SV-13718 are Open (last change 22 Dec), no branch in the product code names them, and `sv6941.qa.shopview.com` does not exist (control: `sv13755` answers).
- **Signs that a site may be there:** a story leaves Open; a branch with one of these numbers (`git branch -r` in the product code); a QA address that answers. Then tell the QA lead and ask whether to start, and whether only the 10 or the whole run.
- **At the start:** ask him for the site address, the sign-in and the requirement page; read the requirement page fully; clone the branch of the site; fence run 99 with the results guard.
