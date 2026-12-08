"""Ship To differences sheet (Skill 23): row updates for PRD v24 and Chris Ward's 8 Dec answers. Draft only; nothing is written to Google."""
import json, os
OUT = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/..")
V24_R4 = ("v24 S12-R4: \"The list keeps its rows as today: invoice rows, and the row for an earlier invoice with a credit applied or reversed "
          "in the period. That credit row shows a blank Ship To.\"")
HOW13 = ("Answer 4 changed to (b), 8 Dec 2026 (replaces the earlier (c)): \"The list keeps its rows as today: invoice rows, plus the row for "
         "an earlier invoice with a credit applied or reversed in the period (SV-11116). That credit row shows a blank Ship To.\" PRD version "
         "24 (8 Dec 2026) S12-R4.")
rows = [
    {"findings_row": 13, "finding": "TP-29", "topic": "Credit rows on the Sales Tax report",
     "old_group": "A. Chris kept the PRD's description",
     "new_group": "B. Chris updated the PRD to match what the engineers built (partly: the credit rows stay)",
     "second_tab2_row_group": "A. Chris kept the PRD's description (partly: the credit row's Ship To is blank)",
     "note": "Skill 23: a finding that is partly A and partly B gets a row in each group, marked \"(partly)\". Tab 2 gains one row; the "
             "Findings tab keeps one row 13.",
     "example": "An invoice to \"Water St Yard\" made yesterday and a credit issued from it today. The report for today lists the credit row "
                "with a blank Ship To; with yesterday included, the invoice row reads \"Kelowna, British Columbia\".",
     "what_the_prd_said": "v22 and v23 S12-R4: \"The list has invoice rows only; credits lower the totals and show no Ship To.\" " + V24_R4,
     "what_the_tech_plan_said": "Phase 4 (in plain words): the Ship To column also shows on credit rows (the original invoice's Ship To); its "
                                "tests check the column on invoice and credit rows. (unchanged)",
     "how_settled": HOW13,
     "what_we_changed": "10005760 changed: it now checks the credit row of an earlier invoice and its blank Ship To (it expected no credit "
                        "row). New ST-S12-13: a credit reversed in the period, blank Ship To (draft key; TMS number after the write).",
     "if_only_prd": {"B row": "Using only PRD version 23: a case expected no credit row, so the credit rows the report keeps would have been "
                              "reported as a bug.",
                     "A row": "Covered."},
     "if_only_tech_plan": {"B row": "Covered (the plan keeps the credit rows).",
                           "A row": "A case would expect the original invoice's Ship To on the credit row, so the agreed blank Ship To would "
                                    "have been reported as a bug."},
     "findings_tab": {"what_the_prd_and_other_sources_said": "v22 and v23 S12-R4: \"The list has invoice rows only; credits lower the "
                                                             "totals and show no Ship To.\" " + V24_R4,
                      "how_it_was_settled": HOW13,
                      "what_we_changed": "10005760 changed (credit row of an earlier invoice, blank Ship To); new ST-S12-13 (credit reversed "
                                         "in the period).",
                      "what_the_update_protects_against": "Our cases reporting the credit rows the report keeps as a bug, or expecting the "
                                                          "original invoice's Ship To on a credit row.",
                      "risk": {"old": "Low", "new": "Medium",
                               "why": "a false bug on a report row would cost a developer and QA cycle (Skill 23 Medium)"},
                      "kind_of_difference": {"old": "Documents written at different times",
                                             "new": "Tech plan describes it differently from the PRD"}},
     "changed_columns": ["group (B, partly) plus a new A (partly) row", "example", "what_the_prd_said", "how_settled", "what_we_changed",
                         "if_only_prd", "if_only_tech_plan", "findings: risk, kind, protects against"]},
    {"findings_row": 12, "finding": "TP-26", "topic": "The toast when the tax falls back",
     "old_group": "B. Chris updated the PRD to match what the engineers built", "new_group": "unchanged (B)",
     "what_the_prd_said_append": "v24 S9-R4: \"When a Ship To change applies that Ship To's own tax and the document's tax changes, a success "
                                 "toast reads...\"; S9-R5: \"When the tax falls back (...) and the document's tax changes, the toast reads "
                                 "\\\"Tax changed back to your usual tax.\\\"\"; new S9-N4: \"A Ship To change that leaves the document's tax "
                                 "the same shows no toast.\"; new S9-N5: \"Change Customer resetting the Ship To (S8-R4) shows no toast, even "
                                 "when the tax changes...\"",
     "how_settled_append": "Answer 26 (a), 8 Dec 2026: \"No toast when the tax stays the same. The toast shows only when the document's tax "
                           "changes.\" PRD version 24 (8 Dec 2026): S9-R4 and S9-R5 reworded, new S9-N4 and S9-N5, now the same as the "
                           "plan's \"when it moved\".",
     "what_we_changed_append": "8 Dec: 10005907 released (no toast when the tax stays the same); new ST-S9-17 and ST-S9-18 (no toast when "
                               "the tax stays the same) and ST-S9-19 (no toast on Change Customer) (draft keys).",
     "if_only_prd_append": "Using only PRD version 23: a toast would have been expected when a pick leaves the tax as it was.",
     "if_only_tech_plan": "Covered.",
     "changed_columns": ["what_the_prd_said", "how_settled", "what_we_changed", "if_only_prd"]},
    {"findings_row": 14, "finding": "TP-31", "topic": "The tech plan and PRD v22",
     "new_group": "unchanged (A)",
     "how_settled_append": "PRD version 24 (8 Dec 2026) wrote in the answers to Dipesh's tech plan questions; the cases follow PRD version 24.",
     "changed_columns": ["how_settled"]},
]
out = {
    "sheet": "https://docs.google.com/spreadsheets/d/1WnHk5jpYElQrgSE8TRWNx1V356cM0tCC3j0KkvX3o9M",
    "note": "Draft only, not written. Neutral wording (Skill 23). Draft keys become TMS numbers after the write. No new finding rows: the "
            "tech plan copy we hold (4 Dec, on PRD v21) says nothing about a unique saved-address Name (new S3-N6) or a toast on Change "
            "Customer (new S9-N5); both came from Dipesh's questions of 8 Dec, which we have not seen in writing. If his updated plan is "
            "shared, read it in full for new rows (Rules 119, 144).",
    "rows": rows,
    "group_totals_after": {"A": {"count": 4, "rows": ["8", "10", "13 (partly)", "14"]},
                           "B": {"count": 7, "rows": ["1", "3", "5", "9", "12", "13 (partly)", "21"]},
                           "C": {"count": 10, "rows": [2, 4, 6, 7, 11, 15, 16, 17, 18, 19]},
                           "D": {"count": 1, "rows": [20]}, "E": {"count": 0, "rows": []},
                           "tab2_rows": 22, "findings": 21},
    "summary_tab_updates": {
        "Settled with Chris Ward": "Questions 1-26 answered: 1-25 on 7 Dec 2026, 26 on 8 Dec 2026; answer 4 changed from (c) to (b) on 8 Dec. "
                                   "Written into PRD versions 22 and 23 (7 Dec) and 24 (8 Dec). The tech-plan questions among them were 2, "
                                   "4, 6, 10 and 16-26.",
        "Totals row (tab 2)": "A. Chris kept the PRD's description: 4 (8, 10, 13 partly, 14). B. Chris updated the PRD to match what the "
                              "engineers built: 7 (1, 3, 5, 9, 12, 13 partly, 21). C. The tech plan covered a detail the PRD did not mention: "
                              "10 (2, 4, 6, 7, 11, 15, 16, 17, 18, 19). D. Same meaning in both, or our own test case needed correcting: 1 (20). "
                              "E. Waiting on Chris Ward's answer: 0.",
        "Using only the earlier PRD": "7 places where the agreed behaviour would have been reported as a bug (group B) and 10 built behaviours "
                                      "without a case (group C).",
        "Using only the tech plan": "4 places where the cases would not have checked the agreed behaviour (group A); none waiting on Chris.",
        "Risk counts": "row 13 moves from Low to Medium: High 3, Medium 10, Low 8 (from High 3, Medium 9, Low 9).",
        "Open": "Nothing waiting on Chris for the plan rows. The one new Ship To question (QUESTIONS.md, S3-N6 for held and one-off addresses) is not a plan difference.",
    },
}
json.dump(out, open(f"{OUT}/SHEET-ROW-UPDATES.json", "w"), indent=1, ensure_ascii=False)
print("rows", len(rows))
