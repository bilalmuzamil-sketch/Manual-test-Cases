# Ship To — PRD code coverage (worker A, 7 Dec 2026)

Source: PRD "Ship To", Confluence 1044676610 v21 (4 Dec 2026, Chris Ward), read in full 7 Dec 2026. Library: `DRAFTS-LIBRARY-2026-12-07.json`.
A key marked * is held (AUTOMATION: HOLD). Keys come from each draft's References field and its internal basis list.

**179 numbered PRD codes: 178 have at least one draft; 1 is not testable by hand (reason below).**

## Numbered requirements

| Code | Requirement (PRD, start) | Drafts |
|---|---|---|
| S1-R1 | New Customer and Edit Customer show a searchable "Ship To" field after "Bill Invoices To" and before Sales Rep… | ST-REL-04*, ST-S1-01, ST-S1-02 |
| S1-R2 | Edit Customer shows the help line "New work orders and part sales ship to this address. Existing ones don't ch… | ST-S1-02 |
| S1-R3 | The field's list is the picker in Story 6, ending with "Add Address". | ST-S1-03 |
| S1-R4 | Picking a saved address makes it the customer's default when the window is saved; picking the customer's own r… | ST-S1-04, ST-S1-05, ST-S1-12 |
| S1-R5 | Saving a default applies only to work orders and part sales created afterwards. | ST-S1-06 |
| S1-R6 | Every saved-address change in New Customer and Edit Customer (Add Address, an edit from a row's edit icon, Del… | ST-S1-07, ST-S1-08, ST-S1-09, ST-S1-10, ST-S1-11, ST-S1-12, ST-S6-14 |
| S1-R7 | Cancel or the close X discards every held change; nothing is saved. | ST-S1-07, ST-S1-09, ST-S1-10, ST-S1-14, ST-S6-14 |
| S1-R8 | Editing an address that Open documents use still asks M2 (Story 10) in Edit Address; the answer is applied at … | ST-S1-13, ST-S1-14 |
| S1-R9 | If the customer's own save fails, the held addresses it created are removed again; nothing is half saved. | ST-S1-26* |
| S1-R10 | A new saved address is never the default until it is picked. | ST-S1-08, ST-S2-07 |
| S1-R11 | The close X, "Cancel" or Escape closes New Customer, Edit Customer, New Work Order and Edit Work Order at once… | ST-REL-13, ST-S1-07, ST-S1-09, ST-S1-15, ST-S1-16, ST-S1-17, ST-S1-18, ST-S1-19, ST-S1-20, ST-S1-21, ST-S1-22 |
| S1-N1 | Without 'Customers → Create & Edit', the window does not open, as today. | ST-S1-23 |
| S1-N2 | On Counter Sale, Edit Customer shows the field disabled, reading "This customer"; Counter Sale keeps no saved … | ST-S1-24, ST-S1-25*, ST-S5-22 |
| S1-N3 | New Customer shows no help line. | ST-S1-01 |
| S2-R1 | When the customer has a default Ship To, the customer page left card shows "Ship To" with the address on one l… | ST-S1-04, ST-S2-01, ST-S2-02 |
| S2-R2 | Users who may change it see "Change" beside the address; it opens a window titled "Ship To". | ST-S2-01, ST-S2-03 |
| S2-R3 | The window shows the help line "New work orders and part sales for [customer] will ship to this address. Exist… | ST-S2-03 |
| S2-R4 | The window has the Ship To field from Story 1 and a "Save" button. | ST-S2-03 |
| S2-R5 | Saving sets the picked default, or clears it for "This customer"; the window closes and the card reloads, with… | ST-S2-04, ST-S2-05 |
| S2-R6 | Address changes made in this window are held and saved only with its Save, as in Edit Customer (S1-R6 to S1-R8… | ST-S2-06, ST-S2-07 |
| S2-R7 | The close X, "Cancel" or Escape closes the window at once when nothing changed; with a new pick or a held addr… | ST-S2-06, ST-S2-08, ST-S2-09 |
| S2-N1 | A customer with no default Ship To shows no "Ship To" line on the card; the default is set in Edit Customer (S… | ST-S1-05, ST-S2-05, ST-S2-10 |
| S2-N2 | Without 'Customers → Create & Edit', "Change" is hidden; the line still shows. | ST-S2-11 |
| S2-N3 | On Counter Sale, no line and no "Change" show. | ST-S2-12 |
| S3-R1 | The window is titled "Add Address" for a new address and "Edit Address" for an existing one, with a close X in… | ST-S3-01, ST-S3-03 |
| S3-R2 | Fields, in order: Name *, Address 1 *, City * beside ZIP/Postal Code *, State/Province * beside Country, Conta… | ST-S3-01 |
| S3-R3 | An empty Address 2 is hidden behind a + beside Address 1 (tooltip "Add Address 2"); an x beside a shown Addres… | ST-S3-01, ST-S3-02 |
| S3-R4 | An address with Address 2 filled opens with Address 2 showing. | ST-S3-03 |
| S3-R5 | Country lists every country of the app's list, with Canada, then United States, then a divider, then the rest … | ST-S3-04 |
| S3-R6 | An existing address keeps its own country; a new address starts as S3-R19 says. | ST-S3-05, ST-S3-08 |
| S3-R7 | For a country with a State/Province list, State/Province is a searchable pick from that list and required. | ST-S3-09 |
| S3-R8 | For a country without a list, State/Province is free text and optional. | ST-S3-10 |
| S3-R9 | ZIP/Postal Code is always required. Canada must read A1A 1A1 and the United States 12345 or 12345-6789; other … | ST-S3-10, ST-S3-11, ST-S3-12, ST-S3-13 |
| S3-R10 | On leaving the field, a Canadian code is shown in capitals with one space (t2c4m5 reads T2C 4M5) and a nine-di… | ST-S3-14, ST-S3-15 |
| S3-R11 | Contact Phone is optional and uses the app's phone format for the country. | ST-S3-16 |
| S3-R12 | Typing in Country after a country is picked starts a new search. This applies to every window that uses the sh… | ST-REL-07, ST-REL-08, ST-REL-09, ST-REL-10, ST-REL-11, ST-REL-12, ST-S3-28 |
| S3-R13 | Address 1 offers address suggestions near the shop's location; picking one fills Address 1, City, State/Provin… | ST-S3-25, ST-S3-26, ST-S3-27 |
| S3-R14 | The footer shows "Cancel" and "Save". Editing a saved address the user may delete, or an address held in the a… | ST-S1-11, ST-S3-01, ST-S3-03, ST-S7-07 |
| S3-R15 | "Delete" asks "Are you sure you want to delete the Ship To address "[name]"? Documents that already use it kee… | ST-S1-10, ST-S1-11, ST-S5-11 |
| S3-R16 | The close X, "Cancel" or Escape closes at once when nothing changed; with a change, it asks "Are you sure you … | ST-S3-22, ST-S3-23, ST-S3-24 |
| S3-R17 | Saving an address whose street, Address 2, city, State/Province and ZIP/Postal match the customer's own addres… | ST-S3-19 |
| S3-R18 | "Use This Customer" sets the field to "This customer" and closes; "Keep This Address" saves the address as typ… | ST-S3-20, ST-S3-21 |
| S3-R19 | A new address's Country starts as the customer's country, else the location's country. In New Customer, the cu… | ST-S3-05, ST-S3-06, ST-S3-07, ST-S6-10 |
| S3-N1 | A missing required field shows "Required" under it and nothing is saved. | ST-S3-09, ST-S3-11, ST-S3-17 |
| S3-N2 | A ZIP/Postal Code of the wrong shape shows "Enter a valid ZIP code" (United States) or "Enter a valid postal c… | ST-S3-12, ST-S3-13 |
| S3-N3 | An address whose street, city and ZIP/Postal match another saved address of this customer shows "Already saved… | ST-S3-18 |
| S3-N4 | Matching ignores capitals and extra spaces, and every space in ZIP/Postal. | ST-S3-18 |
| S3-N5 | Editing a document's one-off address (from its row's edit icon) shows no "Delete". | ST-S5-09 |
| S3-E1 | An address saved before these checks with a State/Province outside its country's list opens with State/Provinc… | ST-S3-30* |
| S3-E2 | An address saved without a country opens in Canada or the United States when its State/Province or ZIP/Postal … | ST-S3-31* |
| S4-R1 | "Taxes" lists "Default Tax Settings" first, then the organization's taxes as "[tax name] ([total rate]%)". "De… | ST-S4-01 |
| S4-R2 | When the same street, city and ZIP/Postal (ignoring capitals and extra spaces, and every space in ZIP/Postal) … | ST-S4-02, ST-S4-03, ST-S4-05, ST-S4-10* |
| S4-R3 | When the same ZIP/Postal was the Ship To ZIP/Postal of a document with a Ship To tax on another street, a gray… | ST-S4-04, ST-S4-05, ST-S4-10* |
| S4-N1 | Without 'Work orders → Create & Edit', Taxes is disabled. | ST-S4-06, ST-S4-10* |
| S4-N2 | A tax deleted in Settings is never listed; an address that held it shows "Default Tax Settings". | ST-S4-07, ST-S8-21 |
| S5-R1 | The card's expanded section shows a "Ship To" field under Bill To. | ST-REL-03*, ST-REL-14, ST-REL-15, ST-S5-01, ST-S5-02 |
| S5-R2 | The field reads "This customer", or the Ship To's name with a hint line under it: street, city. | ST-S5-01, ST-S5-02, ST-S5-03 |
| S5-R3 | The list is the picker in Story 6. Picking a saved address or the customer's own row saves at once. | ST-S5-04, ST-S5-05, ST-S5-25 |
| S5-R4 | "Add Address" opens the window in Story 3 with "Save to this customer's Ship To addresses", ticked by default. | ST-S5-06 |
| S5-R5 | Ticked, the address is saved to the customer and used on this document; unticked, it is a one-off for this doc… | ST-S5-07, ST-S5-08 |
| S5-R6 | A document's one-off address (typed, or the copy of a saved address deleted since) is listed right after the c… | ST-S10-08, ST-S5-08 |
| S5-R7 | The one-off row's edit icon opens Edit Address, which fixes the address on this document only. | ST-S5-09 |
| S5-R8 | Users with 'Customers → Create & Edit' see an edit icon on each saved address; Delete is in that address's Edi… | ST-S1-03, ST-S5-10, ST-S5-11 |
| S5-R9 | On the Customer card, adding, editing or deleting a saved address saves at once. | ST-S10-13, ST-S5-07, ST-S5-10, ST-S5-11 |
| S5-R10 | A one-off address that matches a saved address of this customer is refused with "Already saved as [name]". | ST-S5-12 |
| S5-R11 | The field takes typing like Bill To: Backspace clears the shown text and typing narrows the saved addresses by… | ST-S5-13 |
| S5-N1 | Users without the permission see the field only when the Ship To differs from the customer's own address, read… | ST-S5-14, ST-S5-15, ST-S5-16 |
| S5-N2 | In history mode the field is read-only and shown only when it differs from the customer's own address. | ST-S5-17, ST-S5-18 |
| S5-N3 | When Invoiced, the field is read-only; M1 shows as its tooltip on hover and as an error toast on click or tap. | ST-S5-19, ST-S5-20, ST-S5-24 |
| S5-N4 | Without 'Customers → Create & Edit', "Add Address" makes a one-off only and saved addresses show no edit icon;… | ST-S5-21 |
| S5-N5 | On Counter Sale, "Add Address" makes a one-off only. | ST-S5-22 |
| S5-N6 | A Ship To whose street, Address 2, city, State/Province and ZIP/Postal match the customer's own (ignoring capi… | ST-S11-19, ST-S3-19, ST-S5-16 |
| S5-E1 | A document whose saved address was later deleted keeps its copy, listed as its one-off row (S5-R6). | ST-S10-08 |
| S5-E2 | If the document is invoiced while the page is open, a change is refused with M1. | ST-S5-23 |
| S6-R1 | The list shows the customer's name with "This customer" under it, the document's one-off address when it has o… | ST-S1-03, ST-S5-08, ST-S6-01 |
| S6-R2 | Each saved address shows its name, and under it "[City], [State/Province] · [tax]", e.g. "Kelowna, BC · HST BC… | ST-S1-03, ST-S6-01, ST-S6-02, ST-S6-25* |
| S6-R3 | The current pick shows a check mark. | ST-S1-03, ST-S6-01 |
| S6-R4 | In the Add Address window (Story 3 and Story 5), typing in Name suggests other customers' addresses under the … | ST-S6-03, ST-S6-26* |
| S6-R5 | Suggestions appear once at least three characters other than spaces are typed, 250 milliseconds after typing s… | ST-S6-03, ST-S6-04 |
| S6-R6 | A customer matches when the typed text matches the start of a word in its name, or the start of the whole name… | ST-S6-05, ST-S6-06, ST-S6-24* |
| S6-R7 | At most 5 suggestions show: customers A to Z, each customer's main address first, then its saved addresses by … | ST-S6-07 |
| S6-R8 | Each suggestion has two lines. Line 1: the customer's name in bold, followed by " · [saved address name]" for … | ST-S6-08, ST-S6-09 |
| S6-R9 | Picking a suggestion fills every field from it, and the saved address's tax when it has one; a customer's main… | ST-S6-10, ST-S6-11 |
| S6-R10 | Save follows the window's own rules: on a document the address is a one-off unless "Save to this customer's Sh… | ST-S6-12, ST-S6-13, ST-S6-14, ST-S7-08 |
| S6-R11 | The other customer never changes and nothing links the two customers. | ST-S6-12, ST-S6-15 |
| S6-R12 | After a pick, a gray line under Name reads "Copied from [customer]. Edit anything; [customer] won't change." u… | ST-S6-10, ST-S6-11 |
| S6-R13 | Nothing is highlighted when the suggestions open. Enter, Tab or moving to another field keeps what was typed a… | ST-S6-16, ST-S6-17, ST-S6-18 |
| S6-R14 | The suggestions show only in Add Address, never in Edit Address. | ST-S3-27 |
| S6-N1 | An address this customer already has (same street, city and ZIP/Postal, matched as S3-N4 says) is never sugges… | ST-S6-19 |
| S6-N2 | A main address with no ZIP/Postal, or with a State/Province outside its country's list, is not listed. | ST-S6-20, ST-S6-21* |
| S6-N3 | Without 'Work orders → Create & Edit', the copy brings no tax. | ST-S6-22 |
| S6-N4 | "Add Address" is hidden where the user may not add an address (the asset window without 'Customers → Create & … | ST-S7-09 |
| S7-R1 | New Asset and Edit Asset show a "Ship To" field, reading "This customer" until one of the customer's saved add… | ST-S7-01, ST-S7-02, ST-S7-04 |
| S7-R1a | Anyone who can edit the asset can pick from the customer's saved addresses. | ST-S7-09 |
| S7-R2 | The help line under it reads "New work orders and part sales with this asset ship to this address. Existing on… | ST-S7-01, ST-S7-02 |
| S7-R3 | The customer's row reads its name with "This customer" under it, or "This customer · [default name]" when the … | ST-S7-03 |
| S7-R4 | The asset only points at a saved address of the customer it is created or edited under; it never holds an addr… | ST-S7-17*, ST-S7-19* |
| S7-R5 | "Add Address" holds a new address for the customer, including a copy of another customer's (Story 6), and poin… | ST-S7-05, ST-S7-06, ST-S7-08 |
| S7-R6 | Until Save, a held address shows an edit icon that opens Edit Address, with "Delete"; the customer's saved add… | ST-S7-03, ST-S7-07 |
| S7-R7 | If the asset's save fails, the held addresses created for it are removed again. | ST-S7-16* |
| S7-R8 | The asset page shows "Ship To: [name]" in the asset's details, after Drivetrain, when the asset has one for th… | ST-S7-01, ST-S7-04 |
| S7-R9 | Deleting the saved address puts every asset that pointed at it back on "This customer". | ST-S7-13 |
| S7-R10 | Merging two assets of one customer keeps the destination's Ship To; it takes the merged asset's only when it h… | ST-S7-14, ST-S7-15 |
| S7-N1 | The field is hidden when the customer has no saved addresses, the asset has no Ship To and the user lacks 'Cus… | ST-S7-10 |
| S7-N2 | Without 'Customers → Create & Edit', "Add Address" and the edit icon on unsaved rows are absent, and the serve… | ST-S7-09, ST-S7-18* |
| S7-N3 | An asset moved to another customer has no Ship To for the new customer. | ST-S7-11 |
| S7-N4 | Changing an asset's Ship To never changes an existing document. | ST-S7-12 |
| S8-R1 | A new document with an asset takes the asset's Ship To for that customer, else the customer's default, else "T… | ST-API-05, ST-S8-01, ST-S8-02, ST-S8-04, ST-S8-11 |
| S8-R2 | A new document without an asset takes the customer's default, else "This customer". | ST-S1-06, ST-S8-03, ST-S8-04, ST-S8-07 |
| S8-R3 | A default filled in this way brings its tax. | ST-API-04, ST-S8-05, ST-S8-06, ST-S8-07, ST-S8-13 |
| S8-R4 | Changing an Open document to a different customer resets the Ship To to the new customer's default, else "This… | ST-S8-13, ST-S8-14, ST-S8-15, ST-S8-16 |
| S8-R5 | Splitting a work order, splitting a part sale, or reopening a paid work order onto a new one copies the parent… | ST-S8-17, ST-S8-18, ST-S8-19 |
| S8-R6 | New Work Order and New Part Sale show no Ship To; it shows on the Customer card after creation. | ST-S8-08, ST-S8-09 |
| S8-R7 | S8-R1 to S8-R3 apply to every way a document is created: New Work Order (including from an appointment), from … | ST-S8-07, ST-S8-10, ST-S8-11, ST-S8-12 |
| S8-R8 | An estimate is a new work order in Estimate status and follows the same rules. | ST-S8-01 |
| S8-R9 | A work order created through the Public API takes the same default as New Work Order (S8-R1 to S8-R3); no Publ… | ST-API-01, ST-API-04, ST-API-05 |
| S8-R10 | Change Customer re-defaults from the new customer, never from the asset (S8-R4). | ST-S8-14 |
| S8-N1 | Changing a customer's default, an asset's Ship To or a saved address never changes an existing document (Story… | ST-S1-06, ST-S7-12 |
| S8-N2 | Change Customer on an Invoiced document keeps its Ship To. | ST-S8-20 |
| S8-N3 | A default whose tax was deleted brings no tax. | ST-S8-21 |
| S9-R1 | Picking a saved address by hand applies its tax. | ST-S9-01, ST-S9-11, ST-S9-12 |
| S9-R2 | A one-off address, or a copy of another customer's address, applies the tax chosen with it. | ST-S6-12, ST-S9-02 |
| S9-R3 | The document's tax is, in order: a manual tax change on the document, the customer's Exempt tax, the Ship To's… | ST-REL-02, ST-S9-03, ST-S9-04, ST-S9-05, ST-S9-06, ST-S9-13* |
| S9-R4 | When a Ship To change moves the document's tax, a success toast reads "Tax changed to [tax name] ([rate]%)." a… | ST-S6-12, ST-S9-01, ST-S9-02, ST-S9-07, ST-S9-11 |
| S9-R5 | If the change leaves the document with no tax, the toast reads "Tax changed back to your usual tax." | ST-S9-08 |
| S9-R6 | "This customer" removes the Ship To's tax; the tax falls back as in S9-R3. | ST-S9-07, ST-S9-13* |
| S9-R7 | Deposits are not touched; only the balance moves. | ST-S9-09 |
| S9-N1 | A document whose tax was changed by hand keeps that tax whatever the Ship To. | ST-S9-03 |
| S9-N2 | A customer whose tax is Exempt stays exempt whatever the Ship To. | ST-S9-04 |
| S9-N3 | A Ship To with no tax ("Default Tax Settings") never changes the tax. | ST-S9-06, ST-S9-13* |
| S9-E1 | A tax used by an Open document's Ship To counts as in use and cannot be deleted in Settings, as for any tax in… | ST-S9-10 |
| S10-R1 | Saving an edit asks M2, listing each document as "Work order [number]", "Estimate [number]" or "Part sale [num… | ST-S1-13, ST-S10-01, ST-S10-02, ST-S10-03, ST-S10-13 |
| S10-R2 | The window shows "Invoiced documents never change." under the list. | ST-S10-01, ST-S10-05 |
| S10-R3 | "Just The Saved Address" saves only the address; documents keep their copy. | ST-S10-04 |
| S10-R4 | "Update All" also updates every listed document the user may edit, in one save. | ST-S1-13, ST-S10-05, ST-S10-13 |
| S10-R5 | On an updated document, the tax follows the address only when the document's Ship To tax was the address's old… | ST-S10-06 |
| S10-R6 | Each updated document gets its Work Order Log entries (Story 12). | ST-S10-07 |
| S10-R7 | Deleting a saved address never changes a document; each keeps its copy. | ST-S10-08, ST-S7-13 |
| S10-R8 | Deleting the customer's default leaves the customer with no default. | ST-S10-09 |
| S10-N1 | A document the user may not edit, or at a location the user cannot access, is listed with "(you can't edit it,… | ST-S10-10, ST-S10-11 |
| S10-N2 | When no listed document can be edited, "Update All" is hidden. | ST-S10-11 |
| S10-N3 | With no Open document using the address, the edit saves without asking. | ST-S10-12 |
| S11-R1 | The address row prints at most three blocks, ordered Customer, Bill To, Ship To, Remit Payment To; when all fo… | ST-S11-01, ST-S11-03 |
| S11-R2 | The Ship To block is headed "Ship To" and prints its name, street, Address 2 when filled, "City, State/Provinc… | ST-S11-01, ST-S11-02 |
| S11-R3 | Modern design: Ship To is its own white box with rounded corners and a thin gray border, like the Bill To bloc… | ST-S11-01, ST-S11-09 |
| S11-R4 | Modern design: when a Ship To prints, Bill To and Remit Payment To print as separate boxes instead of today's … | ST-S11-01 |
| S11-R5 | When a fourth block would be needed (Customer, Bill To, Ship To and Remit Payment To), Ship To prints as a ful… | ST-S11-03, ST-S11-04, ST-S11-06 |
| S11-R6 | Legacy design and batch invoice: Ship To is added to the row; with three blocks the middle block's text is cen… | ST-S11-05, ST-S11-08, ST-S11-10, ST-S11-11 |
| S11-R7 | Applies to the modern and legacy invoice and estimate, the part sale invoice, the batch invoice, the credit me… | ST-S11-01, ST-S11-05, ST-S11-07, ST-S11-08, ST-S11-09, ST-S11-10, ST-S11-11, ST-S11-12, ST-S11-13, ST-S11-14, ST-S11-23*, ST-S15-01 |
| S11-R8 | A credit prints its original invoice's Ship To. | ST-S11-12, ST-S11-13, ST-S11-14 |
| S11-R9 | The Print Work Order printout shows a "Ship To" row after Company, only when a Ship To is set: the address as … | ST-S11-16, ST-S11-17 |
| S11-R10 | An invoice prints the Ship To it was created with; an estimate prints the current one. | ST-S11-07, ST-S11-15 |
| S11-N1 | A document with "This customer" prints exactly as without Ship To. | ST-REL-01, ST-S11-11, ST-S11-17 |
| S11-N2 | A Ship To whose street, Address 2, city, State/Province and ZIP/Postal match the Customer block's or the Bill … | ST-S11-18, ST-S11-19, ST-S11-20 |
| S11-N3 | On the legacy design no existing block is moved, hidden or relabeled. | ST-S11-05 |
| S11-N4 | Statements, purchase orders and invoices created before release never print a Ship To. | ST-REL-06*, ST-S11-21, ST-S11-22 |
| S12-R1 | Every Ship To change writes one Work Order Log entry "Ship To changed" showing "[old] → [new]", where each sid… | ST-S10-07, ST-S12-01, ST-S12-02, ST-S12-05, ST-S12-10* |
| S12-R2 | A Ship To change that moves the tax also writes the tax change entry a manual tax change writes. | ST-S12-01, ST-S12-02, ST-S12-03 |
| S12-R3 | Change Customer resetting the Ship To writes the same entries. | ST-S12-03 |
| S12-R4 | The Sales Tax report's invoice list and its export gain a "Ship To" column right after Customer: "[City], [Sta… | ST-REL-05*, ST-S12-06, ST-S12-07, ST-S12-08, ST-S12-09, ST-S12-11* |
| S12-N1 | Saving the same Ship To again writes nothing. | ST-S12-04 |
| S12-N2 | "Ship To" is blank on invoices without one. | ST-REL-05*, ST-S12-06 |
| S13-R1 | The invoice is sent with its Ship To as the QuickBooks shipping address: street, Address 2, city, State/Provin… | ST-S13-01, ST-S13-10 |
| S13-R2 | A credit sent to QuickBooks as a credit memo, including a part sale credit, carries its original invoice's Shi… | ST-S13-03, ST-S13-04, ST-S13-05 |
| S13-R3 | The tax code and tax amount sent are exactly what ShopView sends without a Ship To; the shipping address never… | ST-S13-02 |
| S13-R4 | In a QuickBooks company with Automated Sales Tax on, QuickBooks keeps ShopView's tax total. It only splits tha… | ST-S13-07 |
| S13-R5 | A Ship To in a state where that QuickBooks company does not collect tax keeps ShopView's tax total; QuickBooks… | ST-S13-08 |
| S13-N1 | With "This customer", no shipping address is sent, as today; QuickBooks may fill in the QuickBooks customer's … | ST-S13-06 |
| S13-N2 | If QuickBooks is not connected, nothing is sent and invoicing works as without the integration. | ST-S13-09 |
| S13-N3 | Invoices created before release are not re-sent. | ST-S13-12* |
| S14-R1 | What AccountingHub receives keeps its current format and fields; no Ship To address is sent. | ST-S14-02, ST-S14-04* |
| S14-R2 | When a Ship To set the invoice's tax, the invoice arrives with that tax, as it does today after a manual tax c… | ST-S14-01, ST-S9-12 |
| S14-R3 | Ship To needs no AccountingHub change and no AccountingHub sign-off. | NOT TESTABLE BY HAND: Not testable by hand: a statement about the release process (no AccountingHub change and no sign-off). ST-S14-01, ST-S14-02 and ST-S14-04 show AccountingHub working unchanged. |
| S14-N1 | An invoice with "This customer" reaches AccountingHub exactly as today. | ST-S14-04* |
| S14-N2 | AccountingHub manual invoices have no Ship To. | ST-S14-03 |
| S15-R1 | The invoice data the customer portal reads includes the invoice's Ship To, read-only. Showing it in the portal… | ST-S15-01, ST-S15-03* |
| S15-R2 | The Public API is unchanged: it neither returns nor sets a Ship To. | ST-API-01, ST-API-02 |
| S15-R3 | Updating an asset through the Public API never changes the asset's Ship To. | ST-API-03 |
| S15-N1 | Portal users can never set or change a Ship To. | ST-S15-02 |

## Un-numbered PRD items (Error Handling, form factor, User Feedback rows, release day, Key Decisions, state table, terminology, out of scope)

| Item | What | Drafts |
|---|---|---|
| S1-EH1 | Story 1 Error Handling: Counter Sale refusal message | ST-S1-25* |
| S1-EH2 | Story 1 Error Handling: save fails, error toast, window stays open | ST-S1-26* |
| S2-EH1 | Story 2 Error Handling: save fails | ST-S2-13* |
| S3-EH1 | Story 3 Error Handling: server refusal messages (six) | ST-S3-32* |
| S4-EH1 | Story 4 Error Handling: tax without permission | ST-S4-09* |
| S4-EH2 | Story 4 Error Handling: tax deleted meanwhile | ST-S4-08 |
| S5-EH1 | Story 5 Error Handling: save fails, field keeps previous value | ST-S5-29* |
| S6-EH1 | Story 6 Error Handling: suggestions cannot load | ST-S6-23* |
| S7-EH1 | Story 7 Error Handling: asset pointed at another customer's address | ST-S7-17* |
| S13-EH1 | Story 13 Error Handling: failed sync, Unexported report | ST-S13-11* |
| S3-FF | Story 3 form factor: one column on phones, stacked footer buttons | ST-S3-29 |
| S5-FF | Story 5 form factor: same card on phones | ST-S5-28 |
| S6-FF | Story 6 form factor: tap does what click does | ST-S5-28 |
| S5-PRE | Story 5 prerequisites: which permission changes a part sale's Ship To; Open statuses | ST-S5-25, ST-S5-26, ST-S5-27 |
| S10-PRE | Story 10 prerequisite: Open documents in any location | ST-S10-10 |
| M1 | Feedback M1 | ST-S5-19, ST-S5-20, ST-S5-23 |
| M2 | Feedback M2 (wording rules) | ST-S1-13, ST-S10-01, ST-S10-02, ST-S10-03 |
| M3 | Feedback M3 | ST-S10-10 |
| Delete | Feedback Delete | ST-S5-11 |
| Close | Feedback Close | ST-S3-23 |
| Own | Feedback Own | ST-S3-19 |
| Field-dup | Feedback Field: Already saved as | ST-S3-18 |
| Server | Feedback Server rows | ST-S3-32* |
| Tax-perm | Feedback Tax: permission | ST-S4-09* |
| Tax-deleted | Feedback Tax: deleted meanwhile | ST-S4-08 |
| Counter | Feedback Counter | ST-S1-25* |
| Asset | Feedback Asset | ST-S7-17* |
| Toast | Feedback Toast (both texts) | ST-S9-01, ST-S9-08 |
| Hint | Feedback Hint | ST-S4-04 |
| Picker | Feedback Picker (both texts) | ST-S6-03, ST-S6-10 |
| REL-1 | Release day: Ship To on every Customer card | ST-REL-03*, ST-S5-01, ST-S5-02 |
| REL-2 | Release day: Ship To in New/Edit Customer | ST-REL-04*, ST-S1-01 |
| REL-3 | Release day: Ship To in New/Edit Asset | ST-S7-01, ST-S7-02 |
| REL-4 | Release day: Sales Tax report column, blank | ST-REL-05*, ST-S12-06 |
| REL-5 | Release day: country picker new search in six windows | ST-REL-07, ST-REL-08, ST-REL-09, ST-REL-10, ST-REL-11, ST-REL-12 |
| REL-6 | Release day: close prompt only on change | ST-S1-15, ST-S1-16, ST-S1-17, ST-S1-18, ST-S1-19, ST-S1-20, ST-S1-21, ST-S1-22 |
| REL-NOMIGRATE | Release day: nothing migrated, every document This customer | ST-REL-03*, ST-REL-04* |
| BC-UNCHANGED | Business case: a shop that never sets a Ship To sees everything as before | ST-REL-01, ST-REL-02 |
| GOAL-4 | Goal 4 (same) | ST-REL-01, ST-REL-02 |
| KD-PERM | Key decision: Permissions | ST-S1-23, ST-S2-11, ST-S4-06, ST-S5-14, ST-S5-15, ST-S5-21, ST-S5-26, ST-S5-27, ST-S7-09 |
| KD-FORM | Key decision: form windows never close on a click outside | ST-S3-22, ST-S3-24 |
| KD-PREC | Key decision: tax precedence | ST-S9-03 |
| KD-TAX-ALWAYS | Key decision: a Ship To always applies its tax | ST-S8-05 |
| KD-QB | Key decision: QuickBooks never changes ShopView's tax | ST-S13-02 |
| KD-AH | Key decision: AccountingHub unchanged | ST-S14-02 |
| INT-QB | Feature overview: QuickBooks | ST-S13-01 |
| INT-AH | Feature overview: AccountingHub | ST-S14-01 |
| INT-PORTAL | Feature overview: customer portal | ST-S15-01 |
| INT-API | Feature overview: Public API | ST-API-01 |
| STATE-CHANGE | State table: Change Customer when Invoiced | ST-S8-20 |
| STATE-DELETE | State table: delete a used address | ST-S10-08 |
| STATE-EDIT | State table: edit a used address, Invoiced never changes | ST-S10-05 |
| STATE-INVOICE | State table: create the invoice keeps a copy | ST-S11-15 |
| STATE-REVERSE | State table: reverse makes the Ship To changeable | ST-S11-15, ST-S5-24 |
| STATE-SPLIT | State table: split copies | ST-S8-17 |
| STATE-REOPEN | State table: reopen copies | ST-S8-19 |
| T-OPEN | Terminology: Open / Invoiced statuses (Declined is Open, Paid is Invoiced) | ST-S5-20, ST-S5-25 |
| OOS-AHMANUAL | Out of scope: AccountingHub manual invoices | ST-S14-03 |
| OOS-CLOSE | Out of scope: other windows keep today's close behaviour (SV-13523) | ST-REL-13 |
| OOS-DROPSHIP | Out of scope: purchase orders (drop ship) | ST-S11-22 |
| OOS-LISTS | Out of scope: Work Orders list, Board View, Tech View | ST-REL-14, ST-REL-15 |
| OOS-PORTAL | Out of scope: Ship To shown in the portal | ST-S15-01 |
| OOS-PORTALSET | Out of scope: portal users set a Ship To | ST-S15-02 |
| OOS-STATEMENTS | Out of scope: statements | ST-S11-21 |
| L-21 | Lesson L-21 stress data (long names, no spaces, special characters) | ST-S11-04, ST-S6-02, ST-S6-09 |
| R116 | Rule 116 rounding to the cent | ST-S9-12 |
| VT-SV-13851 | Verification task SV-13851 statement not in the PRD (question 9) | ST-S6-24* |
| VT-SV-13852 | Verification task SV-13852 statement not in the PRD (question 5) | ST-S12-10* |
| VT-SV-13853 | Verification task SV-13853 statement not in the PRD (question 6) | ST-S7-19* |
| VT-SV-13854 | Verification task SV-13854 statements not in the PRD (questions 3, 4) | ST-S11-23*, ST-S12-11* |
| VT-SV-13856 | Verification task SV-13856 statement not in the PRD (question 7) | ST-S4-10* |
| ENG-SV-13636 | Story SV-13636 engineering note not in the PRD (question 11) | ST-S6-26* |

## Parts of a requirement a tester cannot check by hand (case kept, part not asserted)

- S6-R5 "250 milliseconds after typing stops": the steps say "wait a moment"; the exact delay is a developer or automated check.
- S6-R2 "the list is 320px wide": not measurable without tools; left to worker B's design cases (the look). ST-S6-02 checks the "…" and the wrapping tax line.
- S4-R2 "a Ship To tax that still exists": needs a tax deleted while a document's Ship To uses it; S9-E1 blocks that on Open documents and the PRD does not say whether an invoiced document's tax can be deleted. Not asserted.
- S11-R3 "thin gray border" and other looks of the boxes: asserted in plain words in ST-S11-01; the exact look is worker B's design cases.
- Assumptions (90% use "This customer"; 15 or more saved addresses; set at a desk): not requirements, no case.
- Out of scope with nothing to see (tax lookups, a per-location tax switch, shipping charges, carriers, tracking, a Shipped status): no case; absence of a feature that never existed has no screen to check.

## Cases a manual tester cannot run (kept with AUTOMATION: HOLD, flag no_manual = true)

- ST-S1-25 — Saving a Ship To address on Counter Sale is refused — the screen never sends this; only a request from outside the app reaches the refusal
- ST-S1-26 — If saving a customer fails its new addresses are not kept — a manual tester cannot make the save fail; developer or automated check
- ST-S2-13 — If saving the Ship To window fails an error toast shows — a manual tester cannot make the save fail; developer or automated check
- ST-S3-30 — An address saved before the checks opens with State/Province empty — needs an address saved before these checks existed; a tester cannot create one
- ST-S3-31 — An address saved without a country opens in Canada or United States — needs an address saved before these checks existed; a tester cannot create one
- ST-S3-32 — The server refuses an incomplete address with its own messages — the screen never sends this; only a request from outside the app reaches the refusal
- ST-S4-09 — Setting a Ship To tax without the permission is refused — the screen never sends this; only a request from outside the app reaches the refusal
- ST-S5-29 — If the Ship To save fails the field keeps its previous value — a manual tester cannot make the save fail; developer or automated check
- ST-S6-21 — A main address with a region outside its country's list is not suggested — needs an address saved before these checks existed; a tester cannot create one
- ST-S6-23 — If the suggestions cannot load Name still works as a plain field — a manual tester cannot stop the suggestions from loading; developer or automated check
- ST-S7-16 — If the asset's save fails its new addresses are not kept — a manual tester cannot make the save fail; developer or automated check
- ST-S7-17 — Pointing an asset at another customer's address is refused — the screen never sends this; only a request from outside the app reaches the refusal
- ST-S7-18 — Without Customers Create & Edit the server refuses adding an address — the screen never sends this; only a request from outside the app reaches the refusal
- ST-S13-11 — A failed QuickBooks sync of a Ship To invoice goes to the Unexported report — a manual tester cannot make the save fail; developer or automated check
- ST-S15-03 — The invoice data the portal reads includes the Ship To — the data the portal reads is not shown on any screen; developer or automated check

## Cases held on a PO question

- ST-S4-10 — Without Work orders Create & Edit no tax is pre-selected or hinted — waiting on the PO (question 7)
- ST-S6-24 — Another organization's customers are never suggested — waiting on the PO (question 9)
- ST-S6-25 — A saved address with no tax shows its city line in the list — waiting on the PO (question 13)
- ST-S7-19 — Changing an asset's VIN keeps its Ship To — waiting on the PO (question 6)
- ST-S9-13 — Switching to a Ship To with no tax after one with a tax — waiting on the PO (question 2)
- ST-S11-23 — A no-charge document prints the Ship To — waiting on the PO (question 3)
- ST-S12-10 — The Work Order Log search finds a Ship To changed entry — waiting on the PO (question 5)
- ST-S12-11 — A credit row in the Sales Tax report shows its invoice's Ship To — waiting on the PO (question 4)
- ST-S6-26 — A deleted customer's saved addresses are never suggested — waiting on the PO (question 11)

## Cases that run on production after the release

- ST-S13-12 — Invoices made before the release are not sent to QuickBooks again
- ST-S14-04 — A This customer invoice reaches AccountingHub exactly as today
- ST-REL-03 — On release day existing work orders read This customer
- ST-REL-04 — On release day no customer has saved Ship To addresses
- ST-REL-05 — On release day the Sales Tax report's Ship To column is blank
- ST-REL-06 — Invoices made before the release never print a Ship To
