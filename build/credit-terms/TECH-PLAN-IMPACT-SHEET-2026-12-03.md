# Credit Terms — tech plan impact sheet (3 Dec 2026)

QA lead, 3 Dec 2026: "I need to know what in Tech Plan was different than in other sources/PRD etc which helped us correct our test cases,
without changing those test cases what damage could have happened. Can you create a google spreadsheet and explain all this."

Google Sheet: https://docs.google.com/spreadsheets/d/1Lj6A1VrB8DXe-adWxM9qhD2k-DxDfKHQxgxZqHZQKco (owner: the QA lead's account; tabs Summary
and Findings). 19 findings (3 High, 10 Medium, 6 Low); 16 questions to Chris (6-13, 15-22); 9 cases corrected, 17 new. Built from
tms-2026-12-03/TECH-PLAN-FINDINGS-2026-12-03.md, po-answers-2026-12-03/CHRIS-ANSWERS-2026-12-03.md and the PRD diffs v10->v11->v12.

Added 3 Dec 2026 (QA lead: "that sheet then have examples where PRD was correct and Tech Plan was wrong"): tab "PRD vs Tech Plan - who was right"
— every finding grouped A (PRD correct, plan wrong: 2, 3, 4, 5, part of 1), B (plan correct, PRD wrong or out of date: 7, 12, 14, part of 1),
C (PRD silent, plan filled the gap: 6, 8, 9, 10, 11, 16, 17, 18, 19), D (neither: 13, 15), each with a worked example and what following ONLY the
PRD or ONLY the plan would have done. Context: a developer said following the PRD alone would have caused no loss.
