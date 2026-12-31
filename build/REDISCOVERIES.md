# Rediscoveries: things I found out twice (Rule 184)

One row per case. The aim is no new row. Each row says why the saved note was not found, and what was mended.

| Date | What I found out again | Where it stood already | Why it was not found | What was mended |
|---|---|---|---|---|
| 28 Dec 2026 | A labor type belongs to one location (`/api/labour-types` is scoped to the active workplace); test 10005906 failed in Run 3 with "Labor type not found for this workplace" | playbook part 030, "LABOUR RATES", since 4 Aug 2026 | I did not search before I let a test work at another location; and the search put project notes above the playbook and did not know that labor = labour, workplace = location | the search (rare words, one paragraph, learned stores first), the helper `recall_reminder.py`, L1009, the question in `recall_questions.json` |
| 31 Dec 2026 | On a test site a cut connection jumps to the "Environment Sleeping" page (nothing stands above the table), so the jump must be blocked before the message can be seen | SITE-FACTS (sv13755), L0989, `29-offline.spec.ts` since 27 Dec 2026 | I wrote a new script (207) without asking `recall.py "connection lost"` first, although the feature had one | `207-error-texts.spec.ts` blocks the jump itself; question added to `recall_questions.json` |
