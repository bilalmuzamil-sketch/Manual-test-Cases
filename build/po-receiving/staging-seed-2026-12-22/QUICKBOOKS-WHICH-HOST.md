# QuickBooks: which Intuit address for Staging and for the QA sites (facts only, Rule 118)

Source: the "Create Defects from Testrail" session (session_01FWbxRKg4riKCp3gpbbwYzA), named by the QA lead on 22 Dec 2026 as the one to learn
from; read from its branch `claude/test-execution-defects-cdrjsq`: build/kb/APP-ACTIONS-PLAYBOOK/056-quickbooks-sandbox-companies-which-site.md
and build/LEARNINGS-LOG.md L0744-L0746 (proven live 7-9 Dec 2026). Facts only; no rule or procedure is adopted from it.

- **Staging AND the QA sites (`*.qa.shopview.com`) both send to the SANDBOX address `https://sandbox.qbo.intuit.com`**, signed in with the QA
  lead's Intuit login. Companies there: QA 1 CA, QA 1 US, QA 2 CA, QA 2 US, Sandbox Company US f5a8, STAGING Canada.
- The regular address `https://qbo.intuit.com` (companies "CAN Staging", "US staging") is NOT used by Staging or the QA sites today.
- Staging "Staging Heavy Duty - 9919" sends to sandbox company **"STAGING Canada"** (company id 9341456794918254), proved by matching exported invoices.
- QA sites: the company follows the site and the location's real country (qb1 -> QA 1 US / QA 1 CA, qb2 -> QA 2 US / QA 2 CA).
- Other Staging locations: confirm first, never assume ("Connected" proves a connection, not which company). Method: match the location's own
  distinctive customer/vendor names (not Intuit sample names) in each sandbox company, then confirm with a fresh record.
- To change company in the sandbox: `https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=1` shows "Choose your company".
- One Intuit sign-in = one live company at a time; a scripted Intuit sign-in meets a robot check, so a session export from the QA lead is needed.

For test case PR-INV-097 (TMS C10007779, "A US QuickBooks company gets its bill with no tax from ShopView"): the tester opens the bill at
https://sandbox.qbo.intuit.com in the company that the "Las Goku" location sends to. Which sandbox company that is has NOT been proved yet
(Las Goku is not in the other session's table; its connected company holds Intuit's US sample data and US sales-tax agencies).
