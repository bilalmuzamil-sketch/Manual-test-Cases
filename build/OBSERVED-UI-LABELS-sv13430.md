# Observed UI labels — QA site sv13430 (Ship To), build v26.50.3-2d2209a, 22–23 Dec 2026

Each was seen on the build this pass; the walk that saw it is in `build/ship-to-bv/probe/` (screenshots stay private).

| Where | On screen | Walk |
|---|---|---|
| Top search | "Search customers, work orders, parts..." opens a window; type a number, click the row | w85 |
| Work order | tabs Lines, Parts, Notes, Stats, Finance · New Line · Customer card: Contact, Phone, Authorizer, Bill To, Ship To, two arrows = "Change Customer" | w78, w89 |
| Work order three dots | Audit Log ("Work Order Log" window) · Print Work Order · Delete Work Order · Create invoice (only with Require Review off) | w18, w45 |
| Contact change | Confirmation "Would you like to change to the new contact for this asset permanently?" NO / YES | w89 |
| Finance tab | Create Invoice · New Payment · three dots beside it: Reverse, Issue Credit · icons Print, Download, Send Email, Send to Portal | w51, w85, w89 |
| Create Invoice | window "New Customer Payment": Payment Method, Make Payment, Charge Account (credit terms only) | w51 |
| Issue Credit window | Credit Date · Outcome: Issue Store Credit / Issue Refund · Payment Method (refund) · Reason · Parts to return · button "Issue Credit" or "Issue Refund" | w27, w39, w85 |
| Send to Portal | window "Request Customer Approval" → "Send To Portal"; "Successfully sent to Customer Portal" | w89 |
| New Work Order window | Customer and Asset fields, each with "Add"; Save | w10, w16 |
| Edit Customer | Ship To field, Add Address, Edit Address; Delete | w05, w07 |
| New Contact window | First Name, Last Name, Title, Email, Telephone, Mobile, Approves Work, Customer Portal Access | w86 |
| Settings (initials menu) | Settings, Staff, Roles & Permissions, Locations, Departments, Taxes · Labor Rates … · QuickBooks, IBS, Open API · Payment Methods, Credit Terms | w84 |
| Settings → QuickBooks | "Refresh From QuickBooks", "ShopView Taxes" / "QuickBooks Taxes"; "Connect to QuickBooks" when a location is not connected | w84 |
| Settings → Open API | API Keys, Activity Log, API Documentation, Create API Key | w80–w82 |
| API Documentation | Get work order, Create work order, Update work order, Get invoice with totals, Update asset | w83 |
| Roles screen | Page Access → Settings: App Settings, Service, Parts, Finance, Integrations, Data Import, View/Manage Wages · Cross-Cutting Toggles: See Financial Data, See Labor Details, View and Manage AP/AR Data | w79 |
| Customer portal (contact) | Approvals ("Review Needed" / "Previously Reviewed"), Invoices, Assets, Service Requests, Payments, Payment Methods; printer icon on an invoice opens the PDF; estimate: Approve, Decline, Approve All, Submit | w87–w90 |
| QuickBooks (QA 1 CA, QA 1 US) | gear → "Switch company"; search by number. ShopView invoice S-20901 is "S-20901-13430"; ShopView credit CM13430-4414 is "CM-4414(P13430-439)": search the digits and pick the row with your customer's name | qb2, qb5, qb6 |
| QuickBooks refund | shows as "Cheque" (Canada) / "Check" (US) | qb5 |
| QuickBooks US tax | Sales Tax → "Sales tax settings" lists the states; report "Sales Tax Liability Report" | qb4 |
| Customer → Invoices tab | the credit's number shows here; a refunded credit only with "Open only" off | w97, w98 |
| Complete (review switched off, asset without VIN) | window "Missing Details": VIN/Serial #, Mileage, "Finish Work Order"; VIN in use → "Warning!" … merge? "Change VIN/Serial #" / "Yes" | w99 |
| Schedule | empty time beside a technician → "New Work Order" → Customer, Asset, Save; click the card → the number opens the work order in a new tab | w100, w101 |
| Work order line menu | Request part · Add line note · Save as canned line · Story history · Audit log · Add inspection · Edit labor · Authorization required · Decline · Delete line | w105 |
| Start inspection window | Template, Cancel, Start; then "Open" on the line | w106, w107 |
| Inspection form | OK / Not OK / N/A per item, "Mark field OK", "Mark section OK", "Mark all OK", "Save & Exit", "Submit & Generate Report" → window "Sign to complete" → "Sign & Generate Report" | w110–w112 |
| Completed inspection | View PDF · Go To Work Order · Build lines · Reopen | w112 |
| Asset page → Inspections tab | columns Inspection, Status, Completed, Technician, Issues, Work Order, Report, Action; "Build lines" → "Build the lines on": "This work order" / "A new work order" | w113 |
| Settings → Open API → "Create API Key" | Name, Permissions ("Full Access", "Reports - Read"), Rate Limit, Expiry Date (Optional), Cancel, Save | w128 |
| API Documentation, a request page | "Token", id boxes, Body box, "Send API Request", "Response Preview" ("200 OK" / "201 Created") | w121, w123, w125, w129 |
