# Observed UI labels — QA site qb1 (Bill To), build v26.48.3-eb29626, 9 Dec 2026

Every label here was seen on the build this pass. The evidence (screenshot + text dump) for each one is in
`build/bill-to-bv/probe/q01`–`q16` and `build/bill-to-bv/qbo/z01`–`z04`; the walk scripts are next to them.
Signing in to qb1 needs the sign-in cookie on the parent domain (`SSO_GATE_DOMAIN=.qa.shopview.com` for
`build/testing-tools/qa-branch-boot.mjs`), see `build/APP-ACTIONS-PLAYBOOK.md`.

## ShopView (qb1)

| Where | What is on screen | Evidence |
|---|---|---|
| Top menu | Dashboard · Work Orders · Schedule · Customers · Parts · Reports · search box "Search customers, work orders, parts..." | q02, q03 |
| User menu (location name + initials, top right) | Edit Profile · Change Location · My Timesheets · Customer Portal (New) · Billing · What's New · Settings · Logout. "Customer Portal" opened no page from this QA site | q01, q11 |
| Work Orders page | "Create Work Order" button; icon buttons with tooltips "Column Selection", "List", "Tech View", "Board View" | q02, q16 |
| "Create Work Order" | window "New Work Order": Customer, Add Asset, "Save" | q03 |
| Work order, Customer card | customer name with the "Change Customer" button (two arrows, `swap_horiz`); fields Contact, Phone, Title, "Authorizer" (list starts "No authorizer"), "Bill To" (shows "This Customer"; its list starts "<customer> (this customer)", then every customer), IBS# | q02, q07 |
| "Change Customer" window | title "Change Customer"; fields "Customer", "Contact"; buttons "Cancel", "Update Customer" | q07 |
| Work order three-dot menu (top right) | "Audit Log" (opens the "Work Order Log" window) · Timesheets · Add Work Order Fee / Discount · Print Work Order · Delete Work Order | q02, q10 |
| Finance tab icons | tooltips "Download", "Send Email", "Print", "Settings"; buttons "Add Deposit", "Request IBS Approval", "Create Invoice" (before invoicing), "New Payment" | q02, q05, q15 |
| Finance tab, invoice three-dot menu | "Reverse" · "Issue Credit"; "Reverse" opens a "Warning" window: "This action will re-open and undo the invoice. Are you sure you want to proceed?" with "Reverse" and "Cancel" | q10, q11 |
| "Print" on the Finance tab | opens the PDF in a new browser tab (invoice and estimate) | q15 |
| "Send Email" on the Finance tab | window "Sending invoice"; checkbox "Include 'For Customer' Attachments in email"; "Send Email" | q05 |
| Customers page | "New Customer" button (text shown in capitals by the page style); "Search" | q03, q08 |
| "New Customer" window | Name *, Phone, Address 1 (+ for Address 2), City, ZIP/Postal Code, State/Province, Country, Credit Terms, Credit Limit, "Bill Invoices To" (defaults to "This Customer"; list starts "New customer (this customer)"), Sales Representative, Notes, Website, IBS, "Save". Saving opens a "New Contact" window | q08, q12 |
| Customer page, left card | edit icon (top right, opens "Edit Customer"); Address, Phone, Credit term, Credit limit, "Bill Invoices To" with a "Change" link; Contacts / Assets counters; on a payer also a "Pays for" counter (tooltip "Customers billed to this customer by default"; click opens "<name> pays for" with "Close") | q04, q09 |
| "Change" beside Bill Invoices To | window "Bill Invoices To": "New work orders and part sales for <customer> will be billed to this customer. Existing ones don't change." — "Cancel", "Save" | q05 |
| Customer page tabs | Work Orders · Part Sales · Contacts · Assets · Notes · Invoices · Payments · Deposits · Fees & Discounts | q01 |
| Customer Invoices tab | "Open only" toggle, Download / Send Email / print icon (tooltip "Print statement"), "Issue Credit", "New Payment" | q04, q10 |
| "Edit Customer" window | as New Customer plus Default Labor Rate, Default Shop Supplies, Taxes, "PO is required", "Delete", "Save"; under Bill Invoices To: "New work orders and part sales bill to this customer. Existing ones don't change." | q01, q10 |
| "Delete" in Edit Customer | window "Confirmation": "Are you sure you want to delete this company?" — "Cancel", "Delete" (the first click on Delete sometimes only moves focus; a second click opens it) | q12, q14 |
| Deleting a customer that is another customer's default Bill To | window "Delete Customer": "This customer is the default Bill To for <name>. Remove it from that customer first." — the customer's name, "Cancel", "Remove As Default Bill To" | q14 |
| Asset page | tabs Work Orders · Invoices · Notes · Inspections · Maintenance; Work Orders tab filters "Search", "Status", "Customer: All customers", "New" | q08 |
| Reports | ACCOUNTS RECEIVABLE: A/R Aging Summary, A/R Aging Detail, A/R Aging Collection · ACCOUNTING: IBS Batches, "QB Unexported", Export Reports · PERFORMANCE: Sales By Customer, … | q03 |
| Settings → QuickBooks (`/administration/QuickBooks`) | connected ("Refresh From QuickBooks", "Deposit sync enabled", account mappings) | q03 |
| Settings → Roles & Permissions → new role | "See Financial Data" and "View and Manage AP/AR Data" toggles present; **"View History Logs" is not shown on this build** | q01 |
| Locations → edit | includes "Remit To" | q01 |

Throwaway records made and deleted this pass (Rule 107/122): customers "Test-SV-12289 Payer" and "Test-SV-12289 Branch" — both deleted, confirmed gone (q14).

## QuickBooks Online sandbox — labels read in "Sandbox Company US f5a8" (⛔ corrected 9 Dec 2026: that company is linked to no ShopView location; qb1 Fort Worth Fleet Center is Canadian → "QA 1 CA", see `build/SIGN-IN-QUICK-GUIDE.md`; the screens and labels are the same in every QuickBooks company)

| Where | What is on screen | Evidence |
|---|---|---|
| Top search bar | placeholder "Navigate. Find transactions, contacts, help, reports, and more."; typing an invoice number lists it under "Transactions" as "Invoice \| number \| customer \| date \| amount"; clicking it opens the invoice, whose "Customer" field names the QuickBooks customer | z03, z04 |
| Left menu | Customer Hub → Customers & leads (tabs Customers / Leads, "Search", "New customer"); Sales & Get Paid → Invoices | z02, z03 |
| Customer page | tabs Transaction List · Activity Feed · Statements · Recurring Transactions · Customer Details · …; page address carries `nameId=` | z03 |
| Invoices list | columns DATE · NO. · CUSTOMER · AMOUNT · STATUS · ACTION; **the Date filter defaults to "Last 3 months"** (older invoices are hidden until it is widened) | z03 |
| "New customer" form | "Customer display name *", Company name, … | z02 |
