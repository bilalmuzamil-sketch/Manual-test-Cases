# Sales by Technician: Chris Ward's answer to question 34 (saved on his page 27 Dec 2026, 14:58 UTC; read 15:34 UTC)
Question: "A technician was deleted before the report is released. Who gets a line nobody clocked?"
Choice: a (the recommended one). Note, word for word:
> Ana gets all 2.00 hours of line 1, and "Deleted technician" gets the 2.00 hours of line 2. It is the same whether the line was finished or not. When a technician was deleted before the release, ShopView also dropped them from the line, so the report shares the line between the technicians still on it. If Dan was the only one, it goes to "Deleted technician". The report already works this way, so no build change. The PRD sentence was wrong: S4-E5b is corrected in PRD version 41. You can run both tests.

PRD v41 (27 Dec 2026), S4-E5b, the only change against v40:
> S4-E5, S4-E5a and S4-E6 apply to technicians deleted once this report is released. For a technician deleted before then, a line nobody clocked goes to the technicians still assigned, shared evenly (S4-R2), finished or not. If the deleted technician was the only one assigned, it goes to "Deleted technician". Clocked time always follows S4-R1 and S4-E4.

Question 27 is still open.
