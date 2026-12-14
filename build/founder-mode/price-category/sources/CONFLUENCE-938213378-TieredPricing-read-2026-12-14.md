<!-- Confluence 938213378 'Tiered Pricing' (Matt Barge), lastModified Dec 10, 2026, read 2026-12-14 via Atlassian MCP getConfluencePage markdown; body verbatim. Saved here as a source for the Pricing/Category suite (it took over Categories and Matrices sorting from SV-11258). -->

| **Epic** | [SV-11692](https://shopview.atlassian.net/browse/SV-11692) Tiered Pricing |
| --- | --- |
| **Owner** | Matt Barge |
| **Status** | Final design approved by the design authority on Nov 9, 2026. Tech review done. Engineering's tech plan questions answered on Nov 11, 2026. Ready for engineering (Milan Zivanovic). |
| **Design** | [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-f61bce649b8d) (overview; each story links its own pages) |
| **Design authority** | Fabian Bonjean and Mathieu Lachapelle. Mathieu approves the final design after Fabian's review. |

# Tiered Pricing

## 1. Business Case

Heavy-duty shops agree different parts prices with different customers: fleet deals and wholesale rates. ShopView prices parts only by category, so advisors re-price parts by hand on every work order and Part Sale, owners can't see whether an agreement was applied, clients move parts into customer-named categories and lose category reporting, and fleet terms drift until the fleet's own audit finds overcharges. Clients have cancelled, put their launch on hold or become at risk over it. This PRD adds numbered customer pricing tiers that live inside every pricing matrix, set up by category, with a Part Sale matrix beside each work order matrix. Every price stays as it is until the client sets something up, except as S1-R3 lists.

### Workarounds

- **Editing the sell price by hand on each line** — service advisors and parts counter staff, on every work order and Part Sale for those customers. The most common by far: in the last 30 days, 30% of matrix-priced part lines sold at another price, 24% below it, and 39% of Part Sales part lines were priced by hand. It is slow, misses parts a technician adds, and leaves no record of which agreement applied.
- **Giving up** — owners charge everyone the same price, price outside ShopView, or lose the deal. Five accounts that needed customer pricing cancelled or went on hold, and one held its launch.
- **Customer-named categories with their own matrix** — taught by CS since 2024; about 20 clients use them. The advisor switches each part's category on the line by hand. It breaks category reporting and still depends on someone remembering.
- **Fees & Discounts as a tier** — admins save a parts discount on the customer profile so it comes off every part sold to that customer (30 customers in 3 clients). It can only express one flat discount on everything, not terms by category.

## 2. Feature Overview

**Tiers**

- A tier is a numbered price level shared by many customers. Default is tier 1, and every customer starts on it. Tiers have no limit and can't be reordered.
- A new tier opens on its own page and prices as Same as previous tier in every matrix until it is given rules.
- On a tier's page, Set Rule gives the tier one rule in every checked matrix, with Undo.
- A tier with customers can't be archived or deleted; a tier that has priced a line is archived, not deleted. Archived tiers keep their rules and can be reactivated.

**Matrices**

- A matrix is a reusable set of cost ranges with a Default column and a column per active tier. Several categories can share one; a matrix with no categories is Inactive and prices nothing.
- A tier's column is Same as previous tier, Off default price (% Off, $ Off) or From cost (+ $, Markup %, Margin %), set per cost range.
- Each matrix has a Work Order Matrix side and an optional Part Sale Matrix side.
- The matrix page is the only matrix editor. The grid is edited in place; saving a shared matrix asks to change prices in all its categories. A value that sells below cost shows a warning, never a block.
- The Price Part Simulator under the grid shows each tier's price and profit for a typed cost.
- The General Matrix, today's default matrix renamed, prices every category without a matrix of its own.

**Categories**

- The Categories page shows each category's matrix and every tier's rule. A category opens as a page with its matrix's grid.
- A matrix shared by several categories is edited from the matrix, not from a category.
- Uncategorized is a system category on the General Matrix. Deleting a category moves its parts and lines there.

**Customers**

- Each customer has a work order tier and a Part Sales tier, set in Edit Customer or in bulk from a tier. The tier fields show once the client has more than one active tier.
- The customer card on the customer page gains a Pricing section.

**Work orders and Part Sales**

- One lookup prices each part: a typed price, then a fixed price on the part, then the work order's tier in the matrix of the part's category. Fixed line totals work as today.
- A price on a line never changes because a setting, tier or customer changes. Editing a line's cost or category reprices it; a tier-priced line received at a new cost is repriced by the tier it recorded.
- An open work order or Part Sale keeps the tier its customer had when it was made, archived or not; parts added later use that tier's current rules. Moving a customer to another tier affects only work orders and Part Sales made afterwards, or split off.
- Each line records what priced it: the price opens its details, a Priced by column names the source, and a gray icon marks Manual prices. None of it reaches the customer.

**Reports**

- Totals, invoices and accounting use the saved line prices, as today.
- Sales By Tier and Sales By Category ship in the same release under their own PRD.

**Audit Log**

- Changes to matrices, tiers and categories are recorded from release, in an Audit Log on each one and on each list.

**Release day**

- Nothing changes until the client sets something up: every customer is on Default and every price stays the same. There is no feature flag.
- CS helps clients using customer-named categories move onto tiers and delete those categories.

**Out of Scope**

- **Contracts and per-customer part prices.** A later release; a customer who needs their own pricing goes on a one-customer tier. A fixed sell price on catalog parts ([SV-7264](https://shopview.atlassian.net/browse/SV-7264)) is separate.
- **Cost floor.** A later release; the matrix only warns (Story 15).
- **List price on the invoice**, showing a discount ([SV-9648](https://shopview.atlassian.net/browse/SV-9648)). A later release.
- **Vendor pricing, price files, a matrix importer and bulk price upload** ([SV-3978](https://shopview.atlassian.net/browse/SV-3978)). With the import overhaul.
- **Fixed price management** in Settings › Pricing and across locations ([SV-4485](https://shopview.atlassian.net/browse/SV-4485), [SV-5447](https://shopview.atlassian.net/browse/SV-5447); epic [SV-4400](https://shopview.atlassian.net/browse/SV-4400)). Fixed prices work as today.
- **Changing the cost a matrix prices from** ([SV-6607](https://shopview.atlassian.net/browse/SV-6607)). Tiers use the cost on the line.
- **Showing a work order's tier on the work order, and moving its parts to the customer's current tier in bulk** (a fast follow). In this release the work order's tier shows only in the Priced by details; splitting is the way to use a customer's new tier (S11-E6).
- **Repricing saved lines in bulk** (S11-R6). Faster matrix updates and caching ([SV-5163](https://shopview.atlassian.net/browse/SV-5163), [SV-5231](https://shopview.atlassian.net/browse/SV-5231)) are for the tech plan.
- **Customer labor rates and per-customer shop supplies** ([SV-9622](https://shopview.atlassian.net/browse/SV-9622), [SV-10930](https://shopview.atlassian.net/browse/SV-10930), [SV-3576](https://shopview.atlassian.net/browse/SV-3576)).
- **Internal work orders** and how they post to accounting. The Internal Work Orders PRD; tiers price internal customers' parts (S10-E5).
- **Margin % and profit columns on the line** ([SV-4739](https://shopview.atlassian.net/browse/SV-4739), [SV-6229](https://shopview.atlassian.net/browse/SV-6229)).
- **A sell price entered at receiving, and inline Add Part markup per line** ([SV-10601](https://shopview.atlassian.net/browse/SV-10601), [SV-9860](https://shopview.atlassian.net/browse/SV-9860)). If built later, a price typed at receiving counts as Manual.
- **Keeping a sell price typed before the part has a cost** ([SV-10594](https://shopview.atlassian.net/browse/SV-10594)). The calculated price replaces it, as today (S11-R16).
- **Invoices, estimates, printouts, PDFs, the customer portal, QuickBooks, AccountingHub and the Open API** show and receive only the sell price, as today (S12-N3, S18-R1, S18-R4).
- **A customer's tier price on the inventory and catalog screens.** Their Sell price stays the fixed or Default price, as today.
- **Core charges.** Priced outside the matrix, as today; tiers don't price them.

## 3. Jobs to be Done / Goals

> **When** I add parts to a work order for a fleet or wholesale customer, **I want to** see which agreed price applies to each part, **so I can** trust the invoice without checking every line. (Service advisor)

> **When** I agree pricing with a fleet or wholesale customer, **I want to** set it up once and give it to that customer, **so I can** trust that every work order honors it. (Owner, admin or parts manager)

> **When** my brake margins are too thin, **I want to** open Brakes and see and change every tier's price for brakes in one place, **so I can** fix a category's pricing without hunting through tiers. (Parts manager)

> **When** many categories should price the same way, **I want to** build one matrix and give it to all of them, **so I can** change their pricing once. (Parts manager)

> **When** I sell parts to a wholesale or fleet customer, **I want** their price to come up on its own, **so I can** quote quickly. (Parts counter)

> **When** a fleet customer audits my invoices against our agreement, **I want to** show that every part was charged the agreed price, **so I can** keep the deal and get paid without disputes. (Owner, admin, service manager or the client's finance/AR person)

*Out of scope for this release:* when a customer's pricing changes or the wrong customer was picked, update the work order's parts to the right prices in one step (Service advisor).

**Goals**

- A part added to a work order or Part Sale for a customer on a tier is priced by the work order's tier with no hand edit.
- No pricing settings change alters a work order or Part Sale already made: open ones keep their tier, and every price already on a line stays.
- Every part line shows what priced it: a tier, Default, a fixed price, a fixed line total, a hand-entered price or Before tiers.
- From the Categories page, a parts manager sees every category's price for every tier without opening anything.
- Hand pricing halves on work orders. The clients measured are those with a tier pricing parts at 90 days. Their baseline is the share of their work order part lines whose sell price differs from the price the lookup gives, in the 30 days before release. The same query on the same clients at 30 and 90 days after release is the result. Target: half the baseline.
- The counter prices on its own: the same measure on the same clients' Part Sales part lines falls to about half its baseline.
- Clients who want tiers use them. Adoption has no target: 58% of clients have never edited the seeded default matrix and are not expected to set up tiers. At 90 days, report how many clients have a tier pricing parts, and CS checks in with the held and at-risk accounts.
- Every goal is measured with the same read-only production queries as the business case, at 30 and 90 days after release.
- Clients who set nothing up see no change, except as S1-R3 lists: every price, receiving and canned lines included, and every report works exactly as it does today.
- A client can see in the matrix every value that sells a part below cost.
- Customer-named categories are gone within 90 days of release: every client on CS's list of clients using them has deleted them with CS's help, and the parts that came back as Uncategorized have their real categories.

## 4. Key Decisions

- **Tiers live inside matrices, and a category picks one matrix.** Every matrix has a Default column and a column for every tier; a tier without rules of its own is Same as previous tier, down to that matrix's Default, and every new tier starts that way. **Rationale:** parts managers set margins one category at a time and need every tier's price side by side, and no tier is ever without a price. **Rejected:** a tier owning its own matrices; a tier-wide fallback rule in the General Matrix.
- **The General Matrix is today's default matrix, renamed.** It prices every category without a matrix of its own, Uncategorized included. **Rationale:** no price changes on release day, and "Default" stays the tier's word. **Rejected:** a new, empty fallback matrix; the name "Default Matrix".
- **A customer has a work order tier and a separate Part Sales tier, and a matrix can have a separate Part Sale side.** **Rationale:** a fleet can be on Fleet for shop work while a driver buying at the counter pays another price. **Rejected:** one tier for both channels; a client-wide Part Sales default.
- **One lookup prices every part: a typed price, then a fixed price on the part, then the customer's tier.** The line records what priced it. **Rationale:** a fixed price is set for a reason the system can't see, and the sell-price clean-up ([SV-11165](https://shopview.atlassian.net/browse/SV-11165)) needs the same resolver. **Rejected:** a tier overriding a fixed price; two resolvers that could disagree.
- **Pricing settings never change work orders and Part Sales already made.** A price already on a line never changes because pricing settings, a tier or the customer change. An open work order or Part Sale keeps the tier its customer had when it was made, archived or not; parts added later use that tier's current rules. Moving a customer to another tier affects only work orders and Part Sales made afterwards or split off. Editing a line's cost or category reprices that line. A line priced by a tier other than Default and received at a new cost is priced again by the tier it recorded; a Default or before-tiers line keeps its margin. **Rationale:** a customer may already have approved the work order's pricing, and a client who sets nothing up sees no change. **Rejected:** repricing open lines; open work orders following the customer's new tier; a shop-wide receiving switch; the customer's current tier at receiving.
- **A matrix that prices more than one category is edited from the matrix, never from a category.** Saving its grid asks Change All. **Rationale:** from a category, a user assumes they change only that category. **Rejected:** Change All or Save As New Matrix from a category's page.
- **Rule types are grouped by what they work from, with no negative values.** Off default price: % Off, $ Off. From cost: + $, Markup %, Margin %, with today's markup and margin math. **Rationale:** the group names the base once, and prices from existing rules can't move. **Rejected:** rules that take negative amounts; a new margin engine.
- **Matrix, tier and category changes are recorded from release and shown in an Audit Log.** ShopView records none of them today, so the recording is new; the display reuses ShopView's existing audit log. **Rationale:** pricing is where clients most need to see who changed what. **Rejected:** recording with no client screen; matrices and tiers only.
- **Contracts are deferred: a customer who needs their own pricing goes on a one-customer tier.** **Rationale:** a one-customer tier covers the need, and the release stays focused. **Rejected:** customer-specific pricing with dates in this release.

**Permissions**

- **No new permission is added.** Each surface uses existing permissions, named as in settings:
    - Every rule here is enforced, not only hidden (S16-R5). S16-R4, S16-R11 and S16-N5 say what a user with only some of these permissions sees.
    - **Rationale:** each surface already has a permission that fits, and ShopView already requires 'See Financial Data' for parts pricing data. **Rejected:** a new pricing permission; showing matrix rules to users without 'See Financial Data'.

  | Surface | Permissions needed |

  |---|---|

  | Settings › Pricing: the Tiers and Matrices tabs, a tier's page, a matrix's page, the General Matrix and the Price Part Simulator; creating, archiving, reactivating and deleting a tier | 'Settings — Parts' and 'See Financial Data' |

  | The Audit Log of a matrix, a tier or a category, and of the Matrices, Tiers and Categories lists | 'Settings — Parts' and 'See Financial Data', like the pages they're on. Customer names show in a tier's log (S19-R21) |

  | Settings › Pricing: the Fixed Rules tab | 'Settings — Parts', as today |

  | Settings › Categories: the page, and creating, renaming and deleting a category | 'Settings — Parts', as today (the Categories page already requires it) |

  | Settings › Categories: the pricing columns, a category's Pricing Matrix and grid, and editing its matrix | 'Settings — Parts' and 'See Financial Data' |

  | A tier's Customers tab | 'Settings — Parts', 'See Financial Data' and 'Customers — View' |

  | Manage Customers (changing customers' tiers from a tier) | 'Settings — Parts', 'See Financial Data' and 'Customers — Create & Edit' |

  | A customer's tiers in Edit Customer and New Customer | 'Customers — Create & Edit' |

  | The customer page | 'Customers — View'. The pricing section of its customer card, tiers included, also needs 'View and Manage AP/AR Data', which already hides a customer's labor rate and shop supplies in Edit Customer today |

  | The Priced by column, the price details and the Manual icon | 'See Financial Data'. The work order Parts tab itself also needs 'Work Orders — Order Parts', as today |

  | The amber note in Change Customer (S14-R5) | 'See Financial Data' |

  | Typing a price or a cost on a line | The existing line permissions ('Work Order Lines — Create & Edit'; 'Part Sales — Create & Edit') plus 'See Financial Data' |

  | Sales By Tier and Sales By Category | 'Reports — Page Access', like every report. They show costs and margins to everyone with that permission, as Sales by Customer does today: the one exception to S16-R5 (S16-R7) |

## 5. Terminology

- **Client** → a business that has bought ShopView. **Customer** → a client's own customer, who buys parts and service from the client.
- **Tier** → a named, numbered price level shared by many customers, with a column in every matrix. Not a customer category.
- **Default (tier)** → tier 1, which every customer starts on. Clients can rename it; screens show its current name. Not the General Matrix.
- **Matrix** → a reusable set of cost ranges with a Default column and a column per tier, used by one or more categories. Not owned by a tier.
- **General Matrix** → the one matrix that prices every category without a matrix of its own, Uncategorized included. Not the Default tier.
- **Work Order Matrix / Part Sale Matrix** → the two sides of one matrix. Part Sales use the work order side while the Part Sale side is off.
- **Same as previous tier** → a tier column that pays exactly what the tier before it pays in the same matrix, ending at Default. A tier's rule picker reads "Previous tier"; grid cells and summary labels read "Uses previous tier".
- **Off default price** → % Off or $ Off, taken from Default's sell price. **From cost** → + $, Markup % or Margin %, on the part's cost.
- **Mixed rules** → the label of a column whose cost ranges use different From cost types. Never a choice in a picker.
- **Margin % / markup %** → margin is a share of the sell price, markup a share of cost: on a part costing 10, 30% markup sells at 13 and 30% margin at 14.29.
- **Active / Inactive (matrix)** → Active when at least one category uses it (the General Matrix always is); Inactive prices nothing and keeps its rules.
- **Uncategorized** → the system category every new part starts in, always on the General Matrix. Not "no category".
- **Channel** → work orders or Part Sales. Each customer has one tier per channel.
- **Work order's tier** → the tier the customer had for that channel when the work order or Part Sale was made; Default for one already open on release day. It prices every part added while it is open, even after the tier is archived; a work order or Part Sale split off takes the customer's current tier.
- **Pricing source** → what priced a line: Tier, Default, Fixed price, Fixed line total, Manual or Before tiers.
- **Priced by** → the column that names the pricing source. For a tier price it names the work order's tier, even when the rule came from an earlier tier through Same as previous tier.
- **Manual price** → a sell price or margin typed on the line that differs from the calculated one.
- **Fixed price** → a sell price set on the inventory part (Fixed rules). Only a typed price beats it.
- **Before tiers** → lines priced before the release, in price details ("Priced before tiers") and reports.
- **Customer-named category** → a category a client made to price one customer's parts, identified by CS. The system treats it like any other category.
- **Audit Log** → the dialog, from a matrix's, tier's or category's three-dot menu or its list's, showing who changed what and when.
- **Phone / tablet** → a phone is a screen narrower than 768 px; a tablet is 768 px and wider.
- **Vocabulary** → *location* and *customer* in this PRD are *workplace* and *company* in the backend.

## 6. Assumptions

- The largest client has about 270 categories; a matrix has up to 20 cost ranges, most under 5 (S10-R22).
- Most clients need a handful of tiers, and none needs more than 9 by today's customer discounts. The grid fits about 10 tier columns and scrolls sideways beyond that (S4-R27).
- The Open API writes nothing to work orders, and invoices imported from previous software carry no part lines (S11-R7). Engineering verifies this in the tech plan.
- Today's pricing behaves as written under "Pricing today" below. Wherever this PRD says "as today", that is the baseline.

### Pricing today (baseline)

Read from the code and production on 2026-10-06/07.

**How a part's sell price is decided today**

1. A sell price typed on the line wins, if the user can change pricing.
2. Otherwise, a fixed sell price on the inventory part.
3. Otherwise, if the part has a category and a cost above zero: the matrix that holds the part's category, else the default matrix, finds the cost range and applies its markup.
4. Otherwise, no matrix price.

This PRD keeps this order and adds the customer's tier inside step 3.

**Arithmetic**

- Cost is the cost entered on the line, per unit.
- One rule type exists: markup by cost range. Price = cost × (1 + markup), rounded once to the cent, half away from zero.
- Ranges include both ends; a cost below the first range uses the first range's markup, above the last uses the last.
- Negative markup is rejected, so a matrix never prices below the cost it was given. 181 rules in 70 shops are 0% (sell at cost).
- Work order margin = (sell − cost) ÷ sell, per part. Typing a margin on a line prices cost ÷ (1 − margin).
- Editing a cost or category on a line re-runs the matrix lookup (SV-10035). Receiving a special-order part at a new cost keeps the line's margin as a ratio, hand-typed prices included (SV-9965). A part received with no prior cost is priced from the matrix.
- There is no floor between ranges: wherever the markup drops at a boundary, a part that costs more sells for less.

**Categories and matrices**

- Each category has at most one matrix; one matrix can serve many categories.
- Matrices, categories, the default matrix and customers belong to the client, not the location. Inventory parts, fixed rules, Fees & Discounts and labor rates are per location.
- Customer fees and discounts are copied onto a work order when it is created and frozen there.
- A category's tax-exempt setting is copied onto the line.

## 7. Requirements

Design: the [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-f61bce649b8d); each story links its own pages. Layout, styling, sort indicators, scrolling and pinned columns follow the design canvas; this section states only what QA tests.

### Story 1: Release day

As an owner, I want the release to change nothing until I set something up so that no price moves without my say.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-bcf99def4d1c), Page 1, screens 1.1–1.6 Jira: [SV-11693](https://shopview.atlassian.net/browse/SV-11693) Form factor: Desktop only by rule (settings).

Prerequisites:

- The client's existing default matrix and category matrices.

Requirements:

- S1-R1: On release day, the client's existing default matrix is renamed the General Matrix, with its rules unchanged. It prices every category that has no matrix of its own, as it does today.
- S1-R9: Each existing category matrix becomes a matrix in the library with the same name, rules and categories. No category moves to another matrix. A client with no category matrices has only the General Matrix. A category matrix with no rules (today its categories are priced by the default matrix) gets a copy of its client's General Matrix rules on release day, so no price changes; afterwards it keeps its own rules, and later General Matrix edits don't reach it.
- S1-R10: Apart from the rename in S1-R1 and the name suffixes in S1-E9 and S1-E13, no matrix, rule or price changes on release day. No matrix has a tier column other than Default, no matrix has its Part Sale side on, and the client has one tier, Default. The below-cost warning (Story 15) only informs.
- S1-R11: Uncategorized already uses the default matrix and can't be renamed today, so the rename to General Matrix changes nothing for it.
- S1-R2: Every existing customer is on the Default tier for work orders and for Part Sales.
- S1-R3: For a client who changes nothing, no sell price changes on release day. Parts already on work orders and Part Sales keep their prices (S11-R6); they never show the Manual icon, and their details read "Priced before tiers" (S12-R6). A part added afterwards prices exactly as it would have the day before, receiving and canned lines included (S11-R9, S11-R7), except for the rare half-cent ties that now round up (S10-R5), a typed part number that matches a catalog part, now priced by its category (S10-R17), a cost edited to $0.00, now priced at $0.00 (S10-N1), a part on a line with a fixed line total, whose price can differ by a cent from the day before (S10-R13), a cleared sell price, which now goes back to the fixed or calculated price instead of saving $0.00 (S11-R5), a part with a price but no cost received with its first cost, now priced by the work order's tier instead of keeping its price (S11-R9), a part priced by Default, or on a line with a fixed line total, that is returned, which now gets no fixed price (S11-N3), an older part line with no category, now priced by the General Matrix instead of at its cost when its cost is entered or edited, an older inventory part with no category, now shown and valued at the General Matrix's Default price instead of its cost (inventory and Catalog screens, part pickers, Inventory Value), the parts of a line whose fixed line total is removed, now priced again (S11-R6), a copied canned line or line whose labor and parts didn't add up to its fixed line total, which now bills the total, a part dialog saved by a user without 'See Financial Data', which no longer resets a typed price, and a fixed labor price with cents, now stored exactly. Category changes also differ from today: a category changed on a part line, before or after the part is received, now reprices the line with the new category's matrix; a part with a Fixed price keeps it when its category changes in the part dialog, where today the dialog replaces it with the matrix price; and a category changed by a user without 'See Financial Data' now reprices the part (S11-R3, S11-N2, S16-N4). Parts split onto a new work order or Part Sale are priced again, received or not, including prices typed by hand before release (S11-E6), and so are parts moved to another work order or Part Sale (S11-E9). Otherwise parts already received are repriced only when their category changes (S11-R3). A work order or Part Sale already open on release day keeps Default for parts added later, whatever tier its customer is put on (S10-R14).
- S1-R6: Fixed rules are unchanged on release day and work as today, except that a returned part gets a fixed price only when its price was typed by hand or its line was priced before release, unless that price equals the matrix price (S11-N3).
- S1-R7: There is no feature flag. Everything in this PRD ships to every client on release day.
- S1-R8: Before release, the release note (the in-app What's New entry) and the client email explain these changes in plain words:
    1. Settings › Pricing has Tiers, Matrices and Fixed Rules tabs. The default matrix is now called the General Matrix, unchanged.
    2. Settings › Categories shows each category's pricing matrix and every tier's price, and edits it in place.
    3. Matrices gain tier columns, a Part Sale Matrix tab, the % Off, $ Off and + $ rules, the Price Part Simulator, the below-cost warning and an Audit Log. Tiers and categories get an Audit Log too, and the Matrices, Tiers and Categories lists each have one, deleted ones included.
    4. Part lines on work orders and Part Sales show a Priced by column, and the price itself opens the details of what priced it.
    5. The customer card on the customer page gains a Pricing section, and Edit Customer gains the two tier fields once the client has more than one active tier.
    6. A part on a line priced by a tier other than Default, received at a new cost, is priced again by that tier's current rules: the tier the line was priced for, archived or not, not the customer's current one. A line priced by Default keeps its margin, as today, unless the part had no cost; then the work order's tier prices it when it is received with its first cost (S11-R9).
    7. For a customer on a tier other than Default, every part on a canned line is priced by that tier when the canned line is added, not at the sell price saved on the canned line. For a customer on Default, nothing changes (S11-R7). A part with no cost keeps the saved price until its cost comes in (S11-E8).
    8. Change Customer says that existing parts keep their prices.
    9. The new Sales By Tier and Sales By Category reports under Reports › Parts (S17-R2).
    10. For clients using customer-named categories: how to move onto tiers with CS, that deleting those categories moves their parts and past lines to Uncategorized (S1-E1), and to delete them before using Set Rule with % Off or $ Off (S1-E2).
    11. A parts discount saved in a customer's Fees & Discounts still applies on top of their tier price (S17-E1). Clients who used it as a tier remove it when they move the customer onto a tier; CS's heads-up covers the 3 clients who use it today.
    12. Moving a customer to another tier, or archiving a tier, changes nothing on work orders and Part Sales already made: an open one keeps the tier it was made with, for parts added later too, and one open on release day keeps Default. Lines split onto a new work order or Part Sale are priced by the customer's current tier (S10-R14, S11-E6); prices typed by hand before release are priced again when their lines are split. A part moved to another work order or Part Sale is priced by that one's tier (S11-E9), and removing a fixed line total prices its parts again (S11-R6).
    13. Clearing a part's sell price brings back the fixed or calculated price instead of saving $0.00 (S11-R5).
    14. A returned special-order part keeps a fixed price only when its price was typed by hand or its line was priced before release, unless that price equals the matrix price (S11-N3).
    15. Changing a part's category reprices it in more places: on the part line before or after the part is received, and when the change is made by a user without 'See Financial Data'. A Fixed price stays when the category is changed in the part dialog (S11-R3, S11-N2).

Negative Cases:

- S1-N1: None. Nothing in this story is a user action, so there is nothing to refuse.

Edge Cases:

- S1-E1: Clients using customer-named categories keep working as before until they move. Deleting one moves its parts and past lines to Uncategorized (S8-R8, S8-E1); nothing recategorizes them.
- S1-E2: ShopView doesn't detect customer-named categories and blocks nothing in their matrices; Set Rule reaches them too when their matrices are checked (S2-R24). A part still in one whose matrix gives a tier % Off or $ Off can be discounted twice. Example: a Fleet category priced at $160 against a real Default price of $200, then 20% off, gives $128. CS tells each client not to set % Off or $ Off there and to delete these categories before using Set Rule.
- S1-E3: Moving a part out of a customer-named category changes its tax where that category has a different tax-exempt setting. It also moves its QuickBooks revenue to the part's own category (Story 18). The heads-up covers both.
- S1-E9: Two existing matrices with the same name, or with names that differ only in capitals, keep both; the second is named "\<name\> (2)".
- S1-E11: Today's matrix editor doesn't allow gaps or overlaps between ranges, so no existing matrix has one on release day.
- S1-E12: An existing matrix whose first range starts above $0.00 shows its real start in the grid and prices exactly as today: a cost below the first range uses the first range's rule. Once that matrix side is saved, its first range starts at $0.00 (S3-R16), which changes no price.
- S1-E13: An existing category matrix called "General Matrix", in any capitals, has " (old)" added to its name on release day, for example "General Matrix (old)", so the renamed default matrix keeps the name. Its rules and categories don't change.

Error Handling:

- Not applicable: release day runs no user action.

### Story 2: Tiers

As an owner, I want to create and manage numbered price levels so that each kind of customer gets its own pricing.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-c6dec742e918), Page 2, screens 2.1–2.59 Jira: [SV-11694](https://shopview.atlassian.net/browse/SV-11694) Form factor: Desktop only by rule (settings).

Prerequisites:

- The user has 'Settings — Parts' and 'See Financial Data' (S16-R5).

Requirements:

- S2-R1: The Tiers list shows each tier's number, name, customers and status. The Customers column counts the distinct customers on the tier for either channel, with the work order and Part Sales split on hover, on two lines: "Work Orders: 5" and "Part Sales: 4". Default is tier 1. Once Default is renamed, its new name carries the Default badge. The General Matrix and Uncategorized keep the Default badge they carry today; nothing else carries it.
- S2-R25: The Tiers list has a Matrices column: "All" when the tier has its own rules in every Active matrix, otherwise "4/5" (Active matrices where it does, of all Active matrices). Inactive matrices don't count. Default reads "All". The count reads the Work Order Matrix side only; a separate Part Sale side doesn't change it.
- S2-R3: A tier name is required, trimmed, up to 50 characters, and unique among the client's active and archived tiers, ignoring case. The field stops accepting characters at 50. A blank or taken name shows an inline error and nothing is saved; a taken name reads "A tier called \<name\> already exists"; a name an archived tier uses shows "An archived tier is called \<name\>. Rename it first." The names "Manual", "Fixed price", "Fixed line total" and "Before tiers", in any letter case, are reserved for the reports and show "\<name\> is used by the reports. Choose another name.", naming the reserved name as written whatever case was typed ("Fixed price is used by the reports. Choose another name.").
- S2-R15: Each active tier has a number: Default is 1 and the others follow in the order they were created or reactivated, with no gaps. When a tier is archived, the tiers after it move up one number; their order and names never change. Deleting a tier renumbers the later tiers the same way. Tiers can't be reordered. Archived tiers have no number. The number shows as plain text beside the tier's name (no pill or badge) on the Tiers list, in grid headers and in a customer's tier pickers (S9-R30); on the Tiers list it sits under the # header.
- S2-R17: New Tier opens a new tier's page, with no dialog: an empty name field with the cursor in it and the hint "New tiers go last, as Tier \<n\>.", Cancel and Create Tier. Until the tier is created, its matrix list has no checkboxes and no Set Rule, and its Customers tab shows one line, "Create the tier to add customers.", with no Manage Customers. Create Tier creates the tier and stays on its page; it can take customers at once. There is no limit on active or archived tiers. Cancelling, or leaving with no name, creates nothing (S19-R14); once a name is typed, Cancel or leaving asks first (S19-R3).
- S2-R29: Creating a tier shows "\<tier\> created" with "It prices the same as the tier before it until you set its rules."
- S2-R18: A new tier appears as a column in every matrix, priced Same as previous tier until a matrix gives it something else (Story 4).
- S2-R5: Any tier can be renamed, Default included. Edits to its columns price parts from then on. Lines keep the price they recorded; the name shown follows S12-R5. To change a tier's pricing structure, the client can reprice it in place, or archive it, rework it while archived (S2-R6) and reactivate it, or archive it and create a new one.
- S2-R6: A tier other than Default can be archived. An archived tier keeps its columns' rules and stays in reports, but can't be assigned customers (its Customers tab has no Manage Customers; a tier must be reactivated before customers are added), so it prices only parts added to open work orders and Part Sales made while it was active (S10-R14), and it has no column in any active grid or on the Categories page. It can be renamed and its pricing changed from its page (Set Rule, and the archived grid view in S4-R19). Reactivated, it goes last, with the next number, and its columns come back as they were. A tier after it on Same as previous tier keeps following the tier it follows now.
- S2-R26: An archived tier's row menu has Reactivate and Delete. Delete follows S2-R8 and S2-R13, the same in the Tiers list menu and on the tier's page; an archived tier has no customers (S2-R7), so its Delete is either grayed (S2-R13) or asks first (S2-R30). Reactivate applies at once, with no confirmation, and shows "\<tier\> is reactivated. It's now the last tier, Tier \<n\>."
- S2-R30: Archive and Delete ask first. "Archive \<tier\>?" (or "Delete \<tier\>?") names, one per line, each tier whose prices change because it follows this one through Same as previous tier: "These tiers price the same as \<tier\> and will follow \<tier before it\> instead:". After the list, Archive says "Parts already on work orders keep their prices." and Delete says "This can't be undone." (a tier that can be deleted never priced a part, S2-R8). Buttons: Cancel and Archive (or Delete). The list names tiers only, never matrices: every tier that follows this one in any matrix or side, directly or through another tier that follows it. Archived tiers are included, and a tier, archived or not, is listed only when its prices change: an archived tier keeps following the tier it followed when it was archived (S10-E8), so archiving that tier doesn't list it, while deleting a tier that has rules of its own does. If no tier follows it, the question is just "Archive \<tier\>?" or "Delete \<tier\>?" with its own last line. A tier with customers on it is blocked first (S2-R7).
- S2-R7: A tier with customers on it, for either channel, can't be archived or deleted. Archive, and Delete unless it is grayed (S2-R13), open a dialog titled "\<tier\> Can't Be Archived Yet" (or "\<tier\> Can't Be Deleted Yet") that says "\<n\> customers are on \<tier\>. Take them off or move them to another tier first, then archive it. Parts already on their work orders keep their prices." ("then delete it" for Delete) and lists those customers with their channel(s), with the Remove Customers link (S2-R12). The client moves them (Edit Customer or Manage Customers) and tries again. There is no move step in the dialog and no "move all to another tier" action.
- S2-R12: In that dialog, Close is a secondary button at the footer's right, as in every dialog that only informs. A "Remove Customers" link at the footer's left opens that tier's Manage Customers on the Remove tab, so the client can take the customers off and come back to archive. The link shows only to users with 'Customers — Create & Edit'.
- S2-R8: A tier can be deleted only when no customers are on it (S2-R7) and no saved work order, estimate or Part Sale line, open or invoiced, was priced by it (S12-R19), and no open work order, estimate or Part Sale keeps it (S10-R14). These don't block deleting:
    - a customer who was on the tier and was taken off before any part was priced;
    - lines it priced that were later deleted.

  The Default tier can't be archived or deleted. Deleting a tier removes its column from every matrix.
- S2-R13: Delete is grayed, in the Tiers list menu and on the tier's page, only when the tier priced saved lines or open work orders, estimates or Part Sales still keep it (S2-R8), whether or not it has customers. Hovering or focusing it shows the reason in the standard tooltip: "Can't delete \<tier\>. \<n\> open work orders, estimates or Part Sales use it." when open ones keep it, or "\<tier\> priced parts on \<n\> saved lines, so it can't be deleted. Archive it instead." when it priced saved lines (for example "Fleet Test priced parts on 3 saved lines, so it can't be deleted. Archive it instead."). On an archived tier (S2-R26) the last sentence is left off: "Fleet Test priced parts on 3 saved lines, so it can't be deleted." One line reads "1 saved line". When both are true, the saved-lines reason shows. An estimate counts as the work order it belongs to, so it is never counted twice. Otherwise, Archive and Delete on a tier with customers open the dialog in S2-R7. Archive is never grayed; it keeps the data for records and reports.
- S2-R14: The Tiers list shows active tiers by number, then archived tiers A to Z by name. It has a Status filter (Active, Archived) that opens on Active, shows 50 tiers a page, and keeps each user's last filters and page when they come back. With the Status filter on Archived and no archived tier, the list says "No archived tiers yet." With Active, there is always at least Default.
- S2-R28: Clicking an active or archived tier's row on the Tiers list opens its page on the Pricing tab, never a dialog, with the breadcrumb Pricing › Tiers › \<tier\>, also when opened from a link or bookmark. The tier's name is the page title, renamed in place and saved at once. Coming back keeps the list's filter and page (S2-R14).
- S2-R20: A tier's page has Pricing and Customers tabs. Pricing lists every matrix with its categories and two columns, Work Order Matrix and Part Sale Matrix, showing how each side prices the tier ("Same as work orders" when the matrix has no separate Part Sale side), in the grid's words ("Uses previous tier", "10% off", "% markup", "Mixed rules"; S4-R31); the Default tier's Pricing tab lists every matrix with its Default rules. Edit on a matrix's row opens that matrix's page already in edit, with the tier's column in view (S3-R25). On an archived tier's page, Edit opens the archived grid view (S4-R19). The matrix list shows the General Matrix first, then matrices A to Z by name, and loads as the work order list does: the same number at a time, with more loading as the user scrolls.
- S2-R22: The Pricing tab's matrix list has a checkbox on each row and a select-all checkbox in the header, which checks every matrix, Active and Inactive, loaded or not, and shows partly checked when only some are. Checking a row doesn't open the matrix. While any matrix is checked, the design system's bulk action bar shows at the top of the matrix list, as on a work order's lines, and stays in view while scrolling. It shows the count ("2 matrices"), "Set \<tier\> to", one rule picker grouped as in the grid (Off default price: % Off, $ Off; From cost: + $, Markup %, Margin %) that starts on % Off, its value, Set Rule and a clear button that unchecks every matrix. There is no Set Rule For Entire Tier button. The picker has no Previous tier option; a tier is put back on Same as previous tier from each matrix's grid, or with Undo (S2-R27).
- S2-R23: Set Rule asks first: "Set \<tier\>'s Rule?" with "\<tier\> becomes \<rule\> in \<n\> matrices (\<m\> inactive), replacing what it had. Parts already on work orders keep their prices." and Cancel / Set Rule. The count is the checked matrices whose rules for the tier would change; "(\<m\> inactive)" shows only when some are Inactive. When no checked matrix would change, nothing is asked and "\<tier\> already uses \<rule\> in those matrices" shows ("in that matrix" for one).
- S2-R24: On confirm, the tier gets that rule in every range of every checked matrix, Active and Inactive, on the Work Order Matrix side and on each Part Sale side that is on, replacing what it had there (its own rules or Same as previous tier). It never asks Change All (S3-R12 covers grid saves only). Unchecked matrices don't change, and the checks clear. A matrix created afterwards starts the tier as Same as previous tier (S3-R30); a Part Sale side turned on afterwards copies the tier's rule from the work order side (S3-R31).
- S2-R27: The success message reads "\<tier\> set to \<rule\>" with "\<n\> matrices changed.", with Undo and a close button. It stays 20 seconds and pauses while the pointer or keyboard focus is on it. Undo puts back exactly what the tier had in every matrix it changed and shows "Undone" with "\<tier\>'s rules are back."

Dependency: tiers take over the Settings › Pricing page. [SV-11258](https://shopview.atlassian.net/browse/SV-11258) (Settings Pricing and Categories Sorting) changes the same page. Sorting for the Matrices and Categories lists is built here (S6-R6, S7-R4). Fixed Rules sorting stays on SV-11258 and ships separately.

Negative Cases:

- S2-N7: Set Rule is blocked while its value is empty or invalid, with the message by the bar: "Enter a value" (empty), "Enter a % from 0 to 99.99" (% Off) or "Enter a margin from 0 to 99.99" (Margin %). The field doesn't accept a negative value, so typing "-1" enters 1. Cancel in the confirmation, or clearing the checks, changes nothing.
- S2-N8: The Default tier's page has no checkboxes and no Set Rule; Default is priced by each matrix's Default column. Its Customers tab lists its customers with no Manage Customers: customers leave Default from another tier's Manage Customers and return to it by Remove there (S9-R22).

Edge Cases:

- S2-E2: When a tier is archived or deleted, a tier after it priced Same as previous tier now follows the tier before it. Lines already saved keep their prices (S11-R6). An archived tier still prices parts added to the open work orders and Part Sales that keep it (S10-R14).
- S2-E5: Undo is refused once any matrix it would change was saved again after the rule was set. The message names the matrix: "Can't undo: \<matrix\> was saved after this rule was set." When the matrix was deleted after the rule was set, it reads "Can't undo: \<matrix\> was deleted after this rule was set." Nothing changes.

Error Handling:

- If saving a tier fails, the tier's page keeps the typed name and shows today's error toast (Story 19 Error Handling).
- Set Rule and its Undo are all or nothing: if any checked matrix fails, no matrix changes, today's error toast shows and the tier keeps its rules.

### Story 3: Matrices and rules

As a parts manager, I want to price Default and every tier of a matrix on one page so that I can see how they relate and change them together.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-eae0e4fb41b1), Page 3, screens 3.1–3.31 Jira: [SV-11695](https://shopview.atlassian.net/browse/SV-11695); covers [SV-7857](https://shopview.atlassian.net/browse/SV-7857), [SV-9492](https://shopview.atlassian.net/browse/SV-9492) Form factor: Desktop only by rule (settings).

Prerequisites:

- The user has 'Settings — Parts' and 'See Financial Data' (S16-R5).
- The grid itself (columns, cells, editing) is in Story 4; this story covers the matrix as a whole.

Requirements:

- S3-R18: A matrix opens as a page, never a dialog, from every entry point: the Matrices list, a tier's page and a category's page. It replaces today's matrix editor dialog. Its title is the matrix name, renamed in place: the name saves as soon as the field loses focus, apart from Edit, and a name that is blank, under 3 or over 127 characters, or taken shows the inline error and keeps the old name: "Name must be at least 3 characters.", "Name must be 127 characters or fewer." or "A matrix called \<name\> already exists". A new matrix's name saves with the matrix (S3-R30). While the page is in edit, the name saves with Save, like the rest of the page. Under the title, a Categories line shows the categories it prices; the General Matrix's reads "All categories without a matrix (n)". The page has two tabs, Work Order Matrix and Part Sale Matrix, each holding the tier grid (Story 4) and, under it, the Price Part Simulator (Story 5). In view, the Part Sale Matrix tab shows only when Part Sale is on; in edit it always shows (S3-R21). Edit sits at the top right of the page, beside the three-dot menu, and puts the whole page in edit at once: the name, the Categories line (S3-R13), the Part Sale switch (S3-R21) and both tabs' grids, with one Save and one Cancel for the page (S4-R4). Nothing on the page is locked while it is in edit. Switching tabs in edit keeps every change and asks nothing. A tab with unsaved changes shows a dot beside its name. Its three-dot menu has Audit Log (S19-R19).
- S3-R25: Clicking a matrix's name on the Matrices list opens its page in view. Edit on the Matrices list, on a tier's page, or on a category's page whose matrix prices only that category (S7-R13) opens it already in edit. Cancel discards every change and returns it to view, asking first only when something changed (S19-R3).
- S3-R26: Breadcrumbs, with no separate Back link, show where the page was opened from: Pricing › Matrices › \<matrix\>; Categories › \<category\> › \<matrix\> from a category (Uncategorized included); Pricing › Tiers › \<tier\> › \<matrix\> from a tier. Opened from a link or bookmark, the breadcrumb is Pricing › Matrices › \<matrix\>. Breadcrumbs start at the Settings page the user is on, never at Settings: the Settings side menu is always shown, and a Settings crumb would open Organization settings.
- S3-R13: Categories are assigned to a matrix from the matrix page's Categories line, with a multi-select category picker with search and Select all, and from a category's page with its matrix picker (S7-R9). A category on another matrix shows "Now: \<matrix\>" beside it; picking it moves it to this matrix when the matrix is saved. A category removed from the line moves to the General Matrix when the matrix is saved. Uncategorized isn't listed; it always uses the General Matrix. The Categories line can be changed only while the matrix is in Edit, or on a new matrix. Picked categories show on the line at once; their parts are priced by this matrix only after Save (Create Matrix on a new matrix), and Cancel puts them back.
- S3-R28: A matrix used by at least one category is Active; the General Matrix is always Active. A matrix with no categories is Inactive: it prices nothing, keeps its rules, and can be saved that way (a new matrix, a duplicate, or a matrix whose last category was removed). Adding a category makes it Active, and removing its last category makes it Inactive, once the change is saved: on Save on the matrix page (S3-R13), or at once when it's picked on a category's page (S7-R9). The Matrices list shows Active or Inactive as a badge; the matrix page shows Inactive as plain gray text beside the name and nothing when Active.
- S3-R5: A rule is a cost range (start and end, both inclusive) with one calculation, in two groups:
    - Off default price, in tier columns only: % Off (a percent off Default's sell price) and $ Off (a dollar amount off Default's sell price);
    - From cost: + $ (cost plus a dollar amount per unit), Markup % and Margin %.

  No value is negative: like the From cost cells (+ $, Markup % and Margin %), the % Off and $ Off cells don't accept a negative value, so typing "-1" enters 1. A column picks its rule type once (S4-R5), so a matrix can mix calculations across its columns.
- S3-R20: A matrix side has one set of cost ranges, shared by Default and every tier column. Add Range, removing a range and changing a range's end change the ranges for every column; % Off and $ Off keep each range's value with its range.
- S3-R6: Save is blocked, with the cells highlighted and a message naming them, when:
    - a range's end isn't above its start ("Enter an end above \<start\>");
    - a value is empty, a Default cell included ("Enter a value");
    - a value has more than two decimals ("Use at most two decimals");
    - a margin is 100% or more ("Enter a margin from 0 to 99.99"); today's editor converts one silently;
    - a % Off isn't from 0 to 99.99 ("Enter a % from 0 to 99.99");
    - ranges carried from before release leave a gap or overlap (S1-E11);
    - a new matrix's name is empty, under 3 or over 127 characters, as today, or another matrix has it, ignoring case (an inline error under the name).

  0% markup or margin, + $0.00, 0% off and $0.00 off are allowed; they sell at the base price.
- S3-R16: Ranges are entered by their end. The first range starts at $0.00; each later range starts $0.01 above the end of the range before it ("$25.01 to \[end\]"), so ranges never overlap or leave a gap. The first range always starts at $0.00 and the last has no end ("$10,000.01 and up"). Neither can be removed, so every cost is covered. Add Range adds a range before the last one, with every column's cell in it empty; Save asks for each (S3-R6). The new range gets a suggested end, which can be changed: $100.00 when the last range starts at $0.00, otherwise double the end of the range before it. A suggested end is always a whole dollar (.00), and the next range starts $0.01 above it: $0.00 to $100.00, $100.01 to $200.00, $200.01 and up.
- S3-R32: Each range between the first and the last has a delete button at its left (tooltip "Remove this range"), lined up down the grid. A matrix with one or two ranges has none. Removing a range merges it into the range above, which takes its end.
- S3-R23: In every column, the last range copies the calculation and value of the range above it, and follows it when that range changes, is added or removed. Its tooltip reads "Same as the rule above". Editing the last range to a different calculation or value makes it its own rule, kept when the matrix is saved and reopened; editing it back to match makes it follow again. In a matrix with one range, that range has no rule above it to follow.
- S3-R30: A new matrix opens in edit with an empty name, one range from $0.00 with an empty Default cell, Default's picker on Markup %, and every tier on Same as previous tier. The breadcrumb's last crumb reads "New Matrix" until the matrix is named. The Price Part Simulator shows "—" until Default has a value. Nothing is created until Save.
- S3-R21: In edit, the Part Sale Matrix tab has a "Separate Part Sale pricing" switch, off by default. The switch shows only in edit: Part Sale is turned on or off only in edit, and the change saves with Save. The switch has no tooltip. Off, the tab in edit shows only the switch, with no grid, and in view there is no Part Sale Matrix tab; Part Sales of this matrix's categories are priced by its Work Order Matrix.
- S3-R31: Switched on, the Part Sale side starts as a copy of the Work Order Matrix's rules, every tier column included, and once saved prices only Part Sales. Switched off, saved and on again, it starts as a fresh copy; the deleted rules don't come back. The Part Sale grid shows at once as a copy of the Work Order grid as it is on screen, saved or not (archived tiers, which the page doesn't show, are copied from the saved Work Order rules), ready to edit, and is saved with Save; it counts as 1 change, and Cancel turns it off again. A new matrix (S3-R30) can switch it on before Create Matrix.
- S3-R27: Switching it off, in edit, asks first: "Turn Off Part Sale Pricing?" with "Turning off the separate Part Sale matrix will revert the pricing to the work order matrix." and Cancel / Turn Off. On Turn Off the Part Sale grid goes away but its rules are deleted only on Save; it counts as 1 change, and Cancel brings them back.
- S3-R8: Duplicate makes "\<name\> (copy)", or "(copy 2)" and so on when that name is taken, in the library, with the same rules on both sides and every tier column, and no categories. The copy opens on its page. It has no tie to the matrix it came from.
- S3-R9: Deleting a matrix asks first: "Delete \<matrix\>?" with "\<matrix\> prices these categories. Once it's deleted, they use the General Matrix:" and its categories one per line, or "\<matrix\> prices no category." when it has none. When the matrix has priced parts, "Parts already on work orders keep their prices." follows. On delete, its categories move to the General Matrix (S11-R6).
- S3-R12: Only a grid Save asks Change All: saving the grid of a matrix used by more than one category asks it (S4-R16). The General Matrix never asks; it confirms instead (S4-R18). A change to Default's rules also names the tiers that price from Default (S4-R30). Renaming saves without asking; categories save with the grid (S3-R13); the Part Sale switch saves with the page's Save without Change All, and turning it off asks first, because it deletes that side's rules (S3-R27). Otherwise, a matrix used by one category, or by none, saves without asking. A save that changes only categories doesn't ask Change All; it changes only the moved categories' prices.

Negative Cases:

- S3-N3: The General Matrix can't be deleted. Delete is disabled, with the tooltip "The General Matrix can't be deleted. You can edit it."
- S3-N4: The General Matrix's categories can't be picked: it always prices every category without a matrix of its own.

Edge Cases:

- S3-E3: Costs are rounded to the cent, half away from zero, before a rule is chosen. So a cost of $10.005 is $10.01 and falls in exactly one range.
- S3-E4: On release day every range keeps its calculation and value. An existing last range that differs from the range above it becomes its own rule; one that matches starts following. Opening or saving a matrix without editing its rules never changes a price.

Error Handling:

- If saving the matrix fails, today's error toast shows (Story 19 Error Handling). Nothing on the page is saved, on either tab, and the page stays in edit with every change kept.
- Change All is all or nothing: the matrix is saved for every category using it, or not at all.

### Story 4: The tier grid: every tier of a matrix, edited in place

As a parts manager, I want to see and change every tier's rule for every cost range of a matrix where I see them so that I can compare tiers and fix margins in one place.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-45105eba6e0f), Page 4, screens 4.1–4.29 Jira: [SV-12456](https://shopview.atlassian.net/browse/SV-12456) Form factor: Desktop only by rule (settings).

Prerequisites:

- The user has 'Settings — Parts' and 'See Financial Data' (S16-R5).
- The grid is edited on a matrix page (both tabs) and shown read-only on a category's page (Story 7). Rule types, ranges and validation are in Story 3.

Requirements:

- S4-R1: Columns: Cost Range, Default, then each active tier by number. Each tier header shows its number and name, with no tooltip; the archived view's Default header is the one exception (S4-R32). Rows: the matrix side's cost ranges (S3-R20).
- S4-R27: Default and every tier column share the grid's width evenly, in view, in edit and in the Price Part Simulator. A column is never narrower than 128px or wider than 176px. Below 128px the grid scrolls sideways with Cost Range pinned; above 176px the columns stop growing and the spare width stays at the right. The grid is never wider than 1760px. Columns can't be resized; a longer tier name is cut short with "…" and shows in full on hover. On a 1512-wide screen at least Default and 3 tiers show without scrolling.
- S4-R3: Each cell shows its rule in short: "10% off", "$5 off", "Cost + $5" ("Cost + $5.50" with cents), "35% markup", "30% margin". A Same as previous tier column's cells read "Uses previous tier", and hovering one names the tier it follows, by number and name: "Uses previous tier, 2 · Wholesale." When that tier also uses its previous tier, the hover adds the tier whose rule actually prices it, without the tiers in between: "Uses previous tier, 3 · Fleet. Priced by 2 · Wholesale's rule." There is no "How it's priced" row.
- S4-R4: Edit turns every cell on both tabs editable. In edit, the page head shows "No changes yet" or "\<n\> changes" where Edit was, with Cancel and Save and no other button. The count and Save cover the whole page: both tabs, the Categories line, the Part Sale switch and the name. A new matrix has Cancel and Create Matrix in the page head instead. The count is what the user edited, measured against the last saved version, so a value changed and then changed back doesn't count: each cell they changed whose value now differs, each range end that differs, each range added or removed, and each column whose rule type differs counts as one change. A rename counts 1 (renamed back, 0), each category added to or removed from the Categories line counts 1, and the Part Sale switch counts 1 (S3-R31, S3-R27). For example, renaming Stop 40, adding Rotors and removing Pads reads "3 changes". A cell's symbol change (S4-R28) counts 1, even when it makes the column Mixed rules. For example, switching a 3-range column to % Off counts 1 change (its boxes start empty, S4-R7); typing a value in each of its boxes makes 4. Changing one copied value in a Same as previous tier column counts 2: the value, and the column's rule type, since the column now has its own rules (S4-R10). Gray auto-filled values and cells that change only because they follow another column (Same as previous tier) don't count. Nothing changes until Save (S3-R25).
- S4-R5: In edit, each column's rule picker sits under its name in the header. A tier's picker lists, in order: Previous tier (Same as previous tier); Off default price: % Off, $ Off; From cost: + $, Markup %, Margin %. Picking a type applies it to every range of the column and clears its values. Each Cost Range cell has its end (S3-R16).
- S4-R28: In edit, a From cost cell's symbol ($ before the value for + $, % after it for Markup % and Margin %) is a small picker with + $, Markup % and Margin %. Picking one changes that range only and clears its value. Once a column's ranges use different types, its header picker shows "Mixed rules" as its current value (never offered as a choice), its cells each show their own value with their own type ("35% markup", "30% margin"), as S4-R3 says. In view the grid shows no "Mixed rules" label: "Mixed rules" shows only in edit, in the header picker, and in the one-label summaries of S4-R31 (the Categories list, a tier's Pricing tab). "Mixed rules" is only for different types (S4-R31). Picking a type in the header makes the whole column that type again.
- S4-R31: Wherever a column's rules are summed up in one label (the Categories list, a tier's Pricing tab, and the column's header picker for "Mixed rules"):
    - One rule, the same value in every range: the value with its type, for example "35% markup", "30% margin", "Cost + $5", "10% off", "$5 off".
    - Several ranges, all one type, with different values: the type alone, with no value, for example "% markup", "% margin", "Cost + $", "% off", "$ off". This is a normal layered matrix; the General Matrix usually reads "% markup".
    - Ranges of different types: "Mixed rules".

  The grid itself always shows each range's own value (S4-R3). % Off and $ Off cells have no symbol picker: an Off default price column uses one type.
- S4-R29: In edit, Tab moves down the column: from a range to the next range of the same tier, and from the last range to the first range of the next column. Shift+Tab goes back up. The range ends in the Cost Range column work the same way. On a From cost value, Alt+Down opens that range's rule picker (S4-R28), as on any dropdown.
- S4-R7: % Off and $ Off give each cost range its own value, taken off Default's sell price in that range. Picking a new rule type clears the column's values; % Off and $ Off start empty in every range, so auto-fill works there as in a From cost column (S4-R26).
- S4-R26: In edit, typing a value in a range fills every range below it that is empty or was filled this way, in gray, with the same rule type and value. Auto-fill always follows the last range entered in that column: if range 1 is + $ and range 2 is Markup %, ranges 3 and below follow range 2. A gray value can be typed over; a range typed over is left alone afterwards. Save saves every range, gray values included.
- S4-R10: Choosing Same as previous tier fills the column's cells with what the previous tier pays in this matrix (down to Default when that tier is itself Same as previous tier), editable. Saved with those values unchanged, the tier keeps following the previous tier ("Uses previous tier" in view). With any value changed, it saves as the tier's own rules starting from the copied rule types and values.
- S4-R12: Save validates both grids (S3-R6), then saves the whole page at once, both tabs included, after the question in S4-R16 or the confirmation in S4-R18 where they apply. The success toast reads "\<matrix\> saved" with what changed and "Parts already on work orders keep their prices.", for example "1 change: Tier 5 is 28% margin."; the number is the edit bar's count (S4-R4), so it counts the values entered: typing one range's value that auto-fills the rest of a tier counts 1, typing three ranges one by one counts 3. The toast names what changed, one item per tier, Default and range change; each tier's item reads one of three ways. One rule and value in every range: "Tier 5 is 28% margin." The same rule type with a different value per range: "Tier 5 is" and one bullet per range ("$0.00 to $25.00: 35% margin"). More than one rule type: "Tier 5 is multiple rules" and one bullet per type ("+ $", "Margin %"). It names up to three items, then "and \<n\> more" for the remaining items, for example "3 changes: Tier 5 is 28% margin; Default is 35% markup; 1 range added." Gray auto-filled ranges are saved but not counted, so a save can change more ranges than the count names. An item from the Part Sale tab starts with "Part Sale": "Part Sale Tier 5 is 28% margin." A rename, each category added or removed, and the Part Sale switch each get their own item in the same list: "Renamed to Stop 45.", "Rotors added.", "Pads removed.", "Part Sale pricing turned on." / "Part Sale pricing turned off." For example: "3 changes: Renamed to Stop 45; Part Sale pricing turned on; Tier 5 is 28% margin." Change Prices (S4-R16), the General Matrix's confirmation (S4-R18) and S4-R30 are each asked once per Save, covering both tabs. The page returns to view.
- S4-R20: After Save, the cells whose rule changed stay highlighted until the user leaves the page.
- S4-R15: "Default" in every label is the Default tier's current name. If a client renames Default to "Retail", the column, the "Off Retail price" group heading and every price detail follow, including the price details' Default price row, which reads "Retail price". The Priced by column, the Change Customer notice and the reports use the current name, and so do the price details for Default. The Default badge keeps reading "Default".
- S4-R30: Saving a change to Default's rules in any matrix names every tier that prices from Default there: a tier on % Off or $ Off, and a tier on Same as previous tier that reaches Default or such a tier. They are listed one per line under "Default's rules change, and these \<n\> tiers price from Default in this matrix, so they change too:" ("this tier prices … so it changes too" for one). Alone it asks "Change Default's Prices?" with "Parts already on work orders keep their prices." and Cancel / Save. For a matrix used by more than one category the list joins the Change Prices question (S4-R16); for the General Matrix it joins its confirmation (S4-R18). With no such tier, nothing extra is asked. Adding or removing a range, or moving a range's end, is a change to Default's rules (S3-R20). When Default changes on both tabs, one dialog lists each tab's tiers under the tab's name. Saving only the Part Sale switch, on or off, asks nothing: turned on, the Part Sale side is a copy of the Work Order Matrix's rules, so no price changes, and turning it off already asks first (S3-R27).
- S4-R16: Saving the grid of a matrix used by more than one category asks "Change Prices in \<n\> Categories?" with "The \<matrix\> matrix prices \<n\> categories:", every category on its own line, then "Saving changes prices in all \<n\>. Parts already on work orders keep their prices." and Cancel / Change All. It never counts parts or customers.
- S4-R22: Change All saves the edited grid for every category using the matrix.
- S4-R18: Saving the General Matrix never asks Change All; it always saves for every category without a matrix of its own. It confirms first: "Save the General Matrix?" with "This changes prices for \<n\> categories without a matrix of their own." and Cancel / Save. n counts the categories without a matrix of their own, Uncategorized included.
- S4-R19: Edit on an archived tier's Pricing tab opens that matrix's grid in an archived view: Default plus every archived tier as columns, laid out like the active grid, with archived tiers in the order they were archived, earliest first; only the archived tiers' columns can be edited (S4-R32). As in the active grid, the Part Sale Matrix tab shows in view only when Part Sale is on (S3-R18). A notice at the top reads "Archived tiers can't take customers or price new work orders. Open work orders that still use this tier price new parts by its current rules, so a change here reaches them." In the archived view, a Same as previous tier column follows the column directly to its left, as in an active grid; for the first archived tier that is Default. This view shows how the tiers would price if reactivated; a part added to an open work order that keeps an archived tier is priced as in S10-E8. The Price Part Simulator shows under the archived grid for the columns shown, priced the same way, so someone deciding whether to reactivate a tier can see how it would price parts against Default. Active grids never show archived tiers; an archived tier's rules are kept and come back with its column when it is reactivated (S2-R6).
- S4-R32: In the archived grid view, Default's column and the cost ranges are read-only; an info icon beside Default's column header shows the tooltip "Default prices every active customer, so you can't change it here." The page keeps its three-dot menu with Audit Log, the matrix's full log; a save in this view is recorded there like any other change. Saving changes only archived tiers, so it never asks Change Prices (S4-R16), the General Matrix confirmation (S4-R18) or the Default question (S4-R30).

Negative Cases:

- S4-N1: Default's picker lists only the From cost types (+ $, Markup %, Margin %): Default has no Same as previous tier, % Off or $ Off. Its cells can still mix From cost types (S4-R28).

Edge Cases:

- S4-E3: A tier created while a matrix page is in edit appears after the page is saved or cancelled, as Same as previous tier.

Error Handling:

- If the save fails, today's error toast shows (Story 19 Error Handling). Nothing on the page is saved, on either tab, and the page stays in edit with every change kept.

### Story 5: Price Part Simulator

As a parts manager, I want to type any part cost and see what Default and every tier would sell it for and the profit so that I can check a matrix before a customer sees the price.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-1fd8faf92a05), Page 5, screens 5.1–5.4 Jira: [SV-12457](https://shopview.atlassian.net/browse/SV-12457) Form factor: Desktop only by rule (settings).

Prerequisites:

- The user has 'Settings — Parts' and 'See Financial Data' and is on a matrix page (Story 3).

Requirements:

- S5-R1: Under the grid on the matrix page, on both tabs, a separate table titled "Price Part Simulator", with the info tooltip "Enter a part cost to see what each tier would pay for it, and the profit you'd make.", has one Part Cost field, in dollars, starting at $100.00. Its columns line up with the grid's. Tier pages and category pages have no simulator.
- S5-R2: For the typed cost, the table shows, under Default and each active tier, the sell price and the profit ("$12.50 profit") for a part with that cost in a category on this matrix, on that tab's side. Profit is the sell price minus the typed cost, per unit, before Fees & Discounts, rounded to the cent.
- S5-R3: Prices follow Story 10 exactly, Same as previous tier included. A cost on a range boundary is priced by the range that contains it, and a cost with more than two decimals is rounded to the cent first (S3-E3).
- S5-R4: The table updates as the cost is typed and, while the grid is in edit, reflects the unsaved values.
- S5-R5: A negative profit shows in red with a minus sign ("−$11.03 profit"), and a sell price below the typed cost shows the below-cost warning icon with the tooltip "Below cost." (S15-R5).
- S5-R6: Nothing typed in the simulator is saved or changes a price.

Negative Cases:

- S5-N1: An empty cost, zero, or a value that isn't a number: the field shows an error ("Part Cost is a required field", "Part Cost must be more than $0.00" or "Part Cost must be a valid number") and the table shows "—" under every column. While a column's grid cell for that cost is empty or invalid, the table shows "—" under that column.

Edge Cases:

- None beyond S5-R3.

Error Handling:

- Not applicable: the simulator calculates on screen and saves nothing.

### Story 6: Every matrix in one list

As a parts manager, I want one list of reusable matrices so that I can give the same pricing to several categories.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-429b307cf3eb), Page 6, screens 6.1–6.20 Jira: [SV-11696](https://shopview.atlassian.net/browse/SV-11696) Form factor: Desktop only by rule (settings).

Prerequisites:

- The user has 'Settings — Parts' and 'See Financial Data' (S16-R5).

Requirements:

- S6-R11: Settings › Pricing has Tiers, Matrices and Fixed Rules tabs, replacing today's Pricing matrices and Fixed rules tabs. It opens on the Tiers tab. The Fixed Rules tab lists only fixed rules, as today.
- S6-R1: Settings › Pricing › Matrices lists every matrix with Matrix, Status, Categories, Tiers, Work Order Matrix (Default's rules in short) and Part Sale Matrix (its rules in short when the matrix has separate Part Sale pricing, otherwise "Same as work orders"). Status is Active or Inactive (S3-R28), with "No categories use this matrix" on hover for Inactive.
- S6-R10: The Tiers column reads "All" when every active tier has its own rules in that matrix. Otherwise it lists the numbers of the tiers that do ("1, 2, 4"), with their names on hover. Default always counts. Archived tiers never show in this column. The column reads the Work Order Matrix side only; a separate Part Sale side doesn't change it.
- S6-R8: The General Matrix is listed first with the Default badge; its Categories cell reads "All categories without a matrix (n)", where n counts those categories now, Uncategorized included.
- S6-R7: Other matrices show up to three category names, then "+N" with the full list on hover. A matrix with no categories shows "—" and stays in the list.
- S6-R9: Each row has Edit, which opens the matrix page in edit (S3-R25), and a More Actions menu with Duplicate and Delete (S3-R8, S3-R9), as on the Digital Vehicle Inspection templates list. New Matrix opens a new matrix page (S3-R30) that can be cancelled before it is saved (S19-R14).
- S6-R2: The list has a search that matches matrix and category names, and a Status filter (Active, Inactive). The General Matrix matches a search for any category it prices by default. Matched text isn't highlighted.
- S6-R3: A search with no match says 'No matrices match the search "…".' with Clear Search; filters with no match say "No matrices match these filters" with Clear All Filters; a search and filters that together match nothing say "No matrices match the search and filters." with Clear All Filters, which clears both.
- S6-R6: The list shows the General Matrix first, then matrices by name A to Z. It loads as the work order list does: the same number at a time, with more loading as the user scrolls. The Matrix and Categories columns sort. Categories sorts by the number of categories, most first on the first click (S19-R22). Search and sort are kept when the user comes back.

Dependency: this list replaces the pricing matrices sorting work in [SV-11258](https://shopview.atlassian.net/browse/SV-11258). Fixed Rules sorting stays on SV-11258.

Negative Cases:

- None beyond S3-N3 (the General Matrix's Delete is disabled here too).

Edge Cases:

- None beyond S6-R7 (a matrix with no categories) and S6-R3 (no match).

Error Handling:

- A failed load shows "Ooooops! An error occurred" with Try again, keeping the search and sort (S19-R10).

### Story 7: Categories: every category's pricing at a glance

As a parts manager, I want the Categories page to show every category's pricing so that I can find and fix a category's margins quickly.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-e85e12297430), Page 7, screens 7.1–7.17 Jira: [SV-12458](https://shopview.atlassian.net/browse/SV-12458) Form factor: Desktop only by rule (settings).

Prerequisites:

- The user has 'Settings — Parts' to open Categories, and 'See Financial Data' too to see the pricing columns and edit pricing (S16-R8).

Requirements:

- S7-R1: Settings › Categories lists every category, including one with no sales or parts, with Category, Pricing Matrix, Default, then one column per active tier by number, each header with the tier's number and name. Uncategorized is first. The General Matrix shows its Default badge in the Pricing Matrix column.
- S7-R2: Each Default and tier cell shows its Work Order Matrix rule in short, as S4-R31 sets out ("25% margin", "% markup", "Mixed rules", "5% off", "$5 off", "% off"), or "Uses previous tier" for a Same as previous tier column, with the full rule on hover. The hover lists each cost range on its own line, for example "$0.00 to $25.00: 35% markup". A cell with one rule and one cost range has no hover; its short rule is the whole rule. A "Uses previous tier" cell's hover reads as in S4-R3: "Uses previous tier, 3 · Fleet. Priced by 2 · Wholesale's rule." The hover shows the Work Order Matrix rule only; Part Sale rules are on the Part Sale Matrix tab of the matrix page and of the category's page (S7-R6).
- S7-R4: Search matches category and matrix names; the list sorts by Category or Pricing Matrix, with Uncategorized always first. On first load, Uncategorized is first, then categories A to Z by name. The list loads as the work order list does: the same number at a time, with more loading as the user scrolls. Search and sort are kept when the user comes back. A search with no match says 'No categories match the search "…".' with Clear Search.
- S7-R6: Clicking anywhere on a category's row opens its page, never a dialog, with the breadcrumb Categories › \<category\>. The page has its name, renamed in place; its Pricing Matrix picker; QuickBooks Products and Services (only when QuickBooks is connected, as today); Tax Exempt; New Matrix; Delete, in the page's ⋯ menu (S8-R8); then, under the shared-matrix line (S7-R15), Work Order Matrix and Part Sale Matrix tabs, each with that side's tier grid, read-only, with no simulator. When the matrix has no separate Part Sale pricing, the Part Sale Matrix tab says Part Sales use the work order prices, as on the matrix page (S3-R21). Every field today's Edit Category has stays on the page. Edit works as S7-R13 says.
- S7-R13: On a category's page, Edit opens the matrix's page already in edit (S3-R25, S3-R26) when only this category uses the matrix. When the matrix prices more than one category (the General Matrix included), Edit is grayed with the tooltip "Can't edit here. The \<matrix\> matrix prices \<n\> categories, so edit it from the matrix." ("The General Matrix prices \<n\> categories, …"), and a link beside it, "Go to the \<matrix\> matrix" ("Go to the General Matrix"), opens the matrix's page already in edit; the breadcrumb leads back to the category.
- S7-R15: Above the grid, a line names the other categories the matrix prices: "The \<matrix\> matrix also prices \<n\> other categories: \<A\> · \<B\>." ("1 other category" for one). For the General Matrix: "The General Matrix also prices every other category without a matrix of its own (\<n\>)."
- S7-R14: In Settings, the Parts group lists Categories, then Pricing, then Bin Locations. Today it lists Pricing, Bin Locations, then Categories.
- S7-R12: The name, the QuickBooks Products and Services mapping, Tax Exempt and the Pricing Matrix pick each save as soon as they are changed (S7-R9).
- S7-R9: Picking a different Pricing Matrix moves the category at once, shows that matrix's grid, and confirms with "\<category\> now uses \<matrix\>" and "Parts already on work orders keep their prices."
- S7-R11: New Matrix opens a new matrix page (S3-R30) with this category already picked (S3-R13). Create Matrix stays on the new matrix's page, in view, with the breadcrumb back to the category.

Negative Cases:

- S7-N1: Without 'Settings — Parts', there is no Categories page, as today (S16-R8).

Edge Cases:

- None beyond S8-R4 (Uncategorized) and S7-R13 (a shared matrix).

Error Handling:

- If the list fails to load, it shows "Ooooops! An error occurred" with Try again, keeping the search and sort (S19-R10). A failed save keeps everything typed (Story 19).

### Story 8: Categories over time

As an owner, I want category changes to keep my pricing working so that adding, renaming or deleting a category never leaves parts unpriced.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-6ad55665d1fc), Page 8, screens 8.1–8.15 Jira: [SV-11704](https://shopview.atlassian.net/browse/SV-11704) Form factor: Desktop only by rule (settings).

Prerequisites:

- The user has 'Settings — Parts', which the Categories page already requires today. A category's pricing also needs 'See Financial Data'.

Requirements:

- S8-R1: Renaming a category keeps it on the same matrix under the new name, and shows "Category renamed to \<name\>".
- S8-R10: New Category on the Categories page opens a New Category page: a name, a Pricing Matrix (the General Matrix unless another is picked), QuickBooks Products and Services (only when QuickBooks is connected, as today) and Tax Exempt, with the matrix's grid, read-only. A new category is priced for every tier from the start. It has Cancel and Create Category in the page head, like New Tier and New Matrix; nothing is created until Create Category (S19-R14). The breadcrumb's last crumb reads "New Category" until the category is named. Create Category opens the new category's page and shows "\<category\> created" with "Priced by \<matrix\> for every tier."
- S8-R3: Every new part starts in Uncategorized. An advisor can change the category, which reprices the part (S11-R3).
- S8-R4: Uncategorized is a system category. It can't be renamed, deleted or edited, and always uses the General Matrix; no action changes its matrix. Its page is read-only: no rename and no Delete, and its Pricing Matrix and Tax Exempt show grayed and can't be changed. Only QuickBooks Products and Services can be changed (when QuickBooks is connected, as today), so a client can book Uncategorized to a specific P&L account. Its Edit is grayed with a link to the General Matrix, like any category on a shared matrix (S7-R13).
- S8-R8: Today, deleting a category that parts use is blocked ("Category cannot be deleted. It is used in one or more products."); now Delete, on the category's page, asks first instead, and nothing blocks deleting a category other than Uncategorized. It asks "Delete \<category\>?" with "Its parts and lines, invoiced ones included, move to Uncategorized, and its QuickBooks mapping is removed. Invoices already sent aren't sent again; one synced again later books these parts to Uncategorized's QuickBooks item. This can't be undone." and Cancel / Delete (red), with no counts. On confirm the category is deleted, its parts and every line move to Uncategorized (priced by the General Matrix from their next reprice), its QuickBooks product and service mapping is removed, as today, the delete is sent to AccountingHub (S18-R6), and its matrix stays in the library. The Categories list opens with "\<category\> deleted".

Negative Cases:

- S8-N3: Category names are unique, ignoring capitals: "A category called \<name\> already exists". They need at least 3 characters, as today: "Name must be at least 3 characters."

Edge Cases:

- S8-E1: If a category is deleted, every part in it moves to Uncategorized, as today: catalog parts, work order and Part Sale lines (invoiced ones included), canned line parts, and order and delivery items. Past lines report as Uncategorized, so category reports for past periods change; that is accepted for customer-named categories (S1-E1). Invoices already sent to QuickBooks or AccountingHub aren't sent again because their lines moved (S18-R5, S18-R6). A matrix left with no category stays in the library and prices nothing.
- S8-E2: Deleting a category changes no price. The move is not a category change under S11-R3, so it never reprices lines in bulk. A moved part is priced by the General Matrix only the next time it is repriced (its cost or category changes).

Error Handling:

- If a category save fails, display today's error toast; the page keeps what was typed.
- If a Pricing Matrix pick fails to save (S7-R9), the picker goes back to the saved matrix and the error toast reads "The matrix wasn't changed".

### Story 9: Putting customers on tiers

As an owner, I want to put customers on a tier one at a time or in bulk so that their work orders and Part Sales made from then on are priced by it.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-fe2744fac577), Page 9, screens 9.1–9.41 (phone screens at the end) Jira: [SV-11697](https://shopview.atlassian.net/browse/SV-11697); covers [SV-4027](https://shopview.atlassian.net/browse/SV-4027), [SV-2989](https://shopview.atlassian.net/browse/SV-2989) Form factor: Mobile-optimized for viewing and editing one customer's tiers; bulk tools desktop only by rule.

Prerequisites:

- One customer: 'Customers — Create & Edit'. In bulk from a tier: 'Settings — Parts', 'See Financial Data' and 'Customers — Create & Edit' (section 4 Permissions).

Requirements:

- S9-R1: Every customer has a work order tier and a Part Sales tier, chosen independently from the client's active tiers; an archived tier can't be picked. Changing one never changes the other.
- S9-R2: A new customer, an imported one included, starts on Default for both channels. New Customer shows both tier fields, set to Default, to users with 'Customers — Create & Edit' (S9-R31). They are the first pricing fields on New Customer; every other pricing field shows only in Edit Customer today.
- S9-R3: Edit Customer shows the Work Order Tier and Part Sales Tier fields side by side, stacked on a phone, directly under Default Shop Supplies, before Notes. None of Edit Customer's existing fields move.
- S9-R31: Edit Customer and New Customer show the tier fields only when the client has more than one active tier. With only Default, they are hidden and every customer stays on Default.
- S9-R30: The tier pickers list active tiers by number, each shown as its number and name, for example "4 · Fleet". The picker's search matches the number or the name (S19-R18).
- S9-R12: The customer page shows the customer's pricing, read-only, in a section of its customer card headed "Pricing", under IBS. This is the card on the customer page, not the customer card on work orders, Part Sales and imported work orders. The section shows, in order:
    - Labor Rate: the rate at the user's current location, with "Varies by location" when the customer's rate differs at another location;
    - Shop Supplies: "No shop supplies", the customer's own charge, or "Location default";
    - Tax: the name of the tax picked on the customer, exactly as the client named it in Settings, or "Default Tax Settings" when none is picked, as on Edit Customer;
    - Work Order Tier and Part Sales Tier, each with its number, only when the client has more than one active tier (S9-R31).
- S9-R14: The card's own edit icon opens Edit Customer, where tiers, labor rate and shop supplies are changed, as today.
- S9-R15: The whole pricing section, tiers included, shows only to users with 'View and Manage AP/AR Data'. Changing tiers in Edit Customer needs only 'Customers — Create & Edit'.
- S9-R16: The pricing rows show even when the customer has no address. Today the card hides every row, IBS included, for a customer with no address.
- S9-R4: A tier's Customers tab lists its customers with their channel(s). On every active tier but Default (S2-N8), Manage Customers can be opened at any time; an archived tier has none (S2-R6). It has two tabs:
    - Add Customers lists every customer who isn't on the tier for at least one channel;
    - Remove Customers lists the customers on the tier, with the count.

  Each row shows the customer's current work order and Part Sales tiers.
- S9-R17: Manage Customers shows no message above the list, and its tabs have no tooltip: the tab names say what they do.
- S9-R18: Ticking customers shows the design system's dark bulk action bar at the top of the dialog, above the search and the list, as on a work order's lines. It holds:
    - "3 selected";
    - Select All, with the number of customers in the list, while not every customer who can be ticked is ticked. It ticks them for the channels checked in the bar, and for both when the bar's channels are mixed;
    - a Work Orders checkbox and a Part Sales checkbox;
    - the X that clears the selection.
- S9-R19: A channel checkbox in the bar is checked when every ticked customer has that channel, and mixed when only some do. Checking or clearing it sets that channel on every customer ticked at that moment. On the Remove tab, it sets the channels to take them off.
- S9-R20: A customer ticked afterwards starts with both channels it isn't on yet, until it is changed on its row or in the bar.
- S9-R21: Each ticked row has its own Work Orders and Part Sales chips. A chip shows locked when its channel can't change: on Add, a channel the customer is already on; on Remove, a channel they are not on. A locked chip is greyed and shows only its name ("Part Sales"), with no added words.
- S9-R22: A removed customer goes back to Default for that channel.
- S9-R23: The footer sums up the change ("Adding 3 customers: 2 for both, 1 for Work Orders only."). The button names the count: "Add 3 Customers"; on Remove, a red "Remove 2 Customers". Saving shows "\<n\> customers added to \<tier\>" with "New work orders and Part Sales use \<tier\>. Existing ones keep their prices and tier."; on Remove, "\<n\> customers taken off \<tier\>" with "They're back on Default for the channels you picked. Existing work orders and Part Sales keep their prices and tier."
- S9-R24: Switching tabs clears the picks.
- S9-R5: A customer's tiers change only by an explicit action. A customer's row on a tier's Customers tab has no actions menu. One customer is moved to another tier in Edit Customer, from their customer page. Several are moved in the other tier's Manage Customers. There, adding a customer for a channel takes them off the tier they were on for that channel (S9-R1).
- S9-R7: Changing a customer's tier never changes their work orders or Part Sales already made: their prices stay (S11-R6), and open ones keep the tier they were made with (S10-R14). Edit Customer says "Existing work orders and Part Sales keep their prices and tier." under the tier fields; New Customer doesn't. When Save in Edit Customer changes a tier, it shows "\<customer\> saved" with "Existing work orders and Part Sales keep their prices and tier."
- S9-R27: After a customer's tier changes in Edit Customer or Manage Customers, their open work orders and Part Sales keep the tier they were made with, for parts added later too (S10-R14), and their lines show no Manual icon. Price details on those lines name that tier and the customer's tier now (S12-R12), only on that channel: a work order tier change doesn't affect Part Sales.
- S9-R8: The built-in Counter Sale customer can be put on a tier for work orders and for Part Sales, like any customer, so walk-in sales can have their own price. Edit Customer shows an info icon on each of this customer's tier fields, with the tooltip "Every walk-in sale uses this tier." The tooltip shows only on the Counter Sale customer ShopView created when the account was set up; a client-created customer, even one named Counter Sale, is an ordinary customer.
- S9-R9: A tier's Customers tab (the customers on the tier) has:
    - search by customer name;
    - a channel filter (Work Orders, Part Sales, Both): Work Orders lists customers on the tier for work orders only, Part Sales for Part Sales only, and Both for both, so each customer matches one option;
    - sorting by customer name, A to Z by default, and a sortable channel column, with ties broken by customer name;
    - 50 customers a page.

  Its search, filters, sort and page are kept when the user comes back.
- S9-R10: The Manage Customers picker has the same sort. Its search matches the customer's name and the names of their current work order and Part Sales tiers, so typing "Fleet" finds the customers on Fleet. It has no paging: it loads 50 customers at a time as the user scrolls in the dialog. The tab count and Select all cover every customer the search matches, loaded or not.
- S9-R11: The Customers list is unchanged. A customer's tiers are seen on the customer page, in Edit Customer and on a tier's Customers tab.

Negative Cases:

- S9-N1: A ticked customer with neither Work Orders nor Part Sales shows "Pick Work Orders, Part Sales or both." and the button stays off. With nobody ticked, the footer says "No customers picked yet." and the button is off.
- S9-N3: Closing Manage Customers without saving changes nothing.
- S9-N6: The empty states say:
    - a search with no match, on a tier's Customers tab or in Manage Customers: 'No customer matches "…".';
    - the Add tab when every customer is already on the tier: "Every customer is already on Fleet Platinum.";
    - the Remove tab of an empty tier: "No customer is on Fleet Platinum yet.";
    - an active tier's Customers tab with nobody on it: "No customers on \<tier\> yet" with "Add customers to price their parts with this tier." and Manage Customers;
    - an archived tier's Customers tab: "\<tier\> is archived" with Reactivate Tier.

Edge Cases:

- S9-E2: Selecting all of a large customer list (for example 1,284) saves with the spinner, then the confirmation toast.
- S9-E3: A customer can't be deleted when they have work orders or Part Sales, vehicles, linked contacts, transactions, payments or open credit, as today. Deleting a customer with none of these removes their tier assignments.
- S9-E5: On the Add tab, Select All and a channel checked in the bar leave out any customer already on the tier for every channel picked. Those customers aren't ticked, and the footer says how many were skipped ("12 skipped: already on Fleet Platinum for Work Orders."). They never block Save. A customer can still be ticked for a channel they aren't on yet.
- S9-E7: The Remove tab works the same way: customers who aren't on the tier for any channel picked are left out. On both tabs, checking a channel in the bar again skips again. A customer ticked by hand stays ticked for the channels they can still use.
- S9-E6: A bulk add or remove is all or nothing. If any customer fails, nothing is saved and the dialog keeps the picks.

Error Handling:

- If a save fails, today's error toast shows (Story 19 Error Handling). The dialog stays open with the picks kept.

### Story 10: How a part is priced

As a service advisor, I want every part priced by one clear rule so that the same part costs the same customer the same thing every time.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-e4a475467edc), Page 10, screens 10.1–10.12 Jira: [SV-11699](https://shopview.atlassian.net/browse/SV-11699); covers [SV-11165](https://shopview.atlassian.net/browse/SV-11165), [SV-4387](https://shopview.atlassian.net/browse/SV-4387), [SV-7160](https://shopview.atlassian.net/browse/SV-7160), [SV-5744](https://shopview.atlassian.net/browse/SV-5744), [SV-9414](https://shopview.atlassian.net/browse/SV-9414) Form factor: Mobile-optimized: the phone part request prices parts by the same order, with no Priced by column or price details (Story 12).

Prerequisites:

- The part is on a work order or a Part Sale with a customer.
- The part has a cost above $0.00.

Requirements:

- S10-R1: Unless the part is on a line with a fixed line total (S10-R13), the system prices a part by the first of these that applies, in order:

  | Order | What applies | Pricing source |

  |---|---|---|

  | 1 | A sell price or margin typed on the line, by a user allowed to change pricing | Manual |

  | 2 | A fixed sell price on the part | Fixed price |

  | 3 | The work order's tier: the customer's tier for this channel (work order tier on work orders, Part Sales tier on Part Sales) when the work order or Part Sale was made (S10-R14), in the matrix of the part's category | Tier, or Default when the customer is on Default |

  Every way a part reaches a work order or Part Sale is priced by this order (S11-R7), and the line records what priced it (S12-R4).
- S10-R17: The part's category gives the matrix: the category's own matrix, or the General Matrix when the category has none. A category uses one matrix; one matrix can price several categories. A part number typed on the add row that matches a catalog part is priced by that part's own category, the same as picking it; today it gets Uncategorized's price.
- S10-R18: On a work order, the matrix's Work Order Matrix side prices the part. On a Part Sale, its Part Sale Matrix side prices the part when that side is on, otherwise its Work Order Matrix side (S3-R21). This holds for the General Matrix too.
- S10-R19: A customer on Default pays that side's Default column.
- S10-R20: A customer on another tier pays that tier's column on that side:
    - From cost (+ $, Markup %, Margin %): the tier's own rule for the part's cost;
    - % Off: Default's price for the part on that side, less the percent set for the part's cost range;
    - $ Off: Default's price for the part on that side, less the amount set for the part's cost range, never below $0.00;
    - Same as previous tier: exactly what the tier before it (by number) pays in the same matrix and side, following each Same as previous tier in turn, ending at Default.
- S10-R21: A tier never borrows from another matrix: the General Matrix prices only categories without a matrix of their own. A tier on Same as previous tier in a category's matrix is priced from that matrix, even when the General Matrix gives the tier something else.
- S10-R2: Default's column always prices a part that has a cost, so every tier, through Same as previous tier, always has a price. Fees & Discounts apply after the line prices, as today (S17-E1).
- S10-R3: Inside a column, the rule whose cost range contains the part's cost applies. A cost above the last range's start is priced by the last rule ([SV-4409](https://shopview.atlassian.net/browse/SV-4409)). Start and end are both inclusive, and ranges have no gaps (S3-R16), so every cost falls in exactly one range.
- S10-R4: Each calculation gives the sell price this way:
    - Markup % or Margin %: the value entered drives the price, with the same math ShopView uses today (markup: cost × (1 + markup); margin: cost ÷ (1 − margin)). % Off, $ Off and + $ are the only new calculations;
    - \+ $: the cost plus the amount, per unit;
    - % Off: the price the Default column gives that part at that moment, on the same matrix side, less the percent;
    - $ Off: that Default price less the amount, per unit; a result below $0.00 is $0.00.
- S10-R5: Sell prices are rounded to the cent, half away from zero, exactly, so the simulator, the grid, line prices and reports always agree. Today's markup math rounds about 1 in 1,300 half-cent ties down; those prices are one cent higher for parts priced from release day. Every price shown is rounded to the cent.
- S10-R15: % Off rounds the Default price to the cent first, then applies the discount and rounds again. So the discount is always exactly the percentage off the Default price the client sees. Example: a Default price of $10.005 shows as $10.01, and 10% off gives $9.01 (rounding once would give $9.00).
- S10-R6: + $ amounts apply per unit and are plain amounts, like every price in ShopView today. ShopView doesn't convert currencies. The line total is the unit sell price times the quantity.
- S10-R7: The cost used is the cost on the line, per unit, as matrices use today.
- S10-R11: A customer's tiers price the same at every location. They are client-wide, like matrices, categories and customers.
- S10-R16: What is set per location is unchanged. A fixed sell price belongs to the location's inventory part, so the same customer can get a fixed price on a part at one location and their tier price at another. Fees & Discounts and labor rates follow the location, as today.
- S10-R12: Special-order and catalog-only parts are priced by the same order as inventory parts. They can't carry a fixed price, so a typed price applies first, then the customer's tier. A special-order part with no cost is priced when its cost is entered or it is received (S11-R1, S11-R9).
- S10-R13: A part on a line with a fixed line total is priced by that line. The customer pays the line's fixed total. The line stores the fixed total's parts amount (the fixed total less its labor) and splits it across its parts in proportion to each part's cost times its quantity, in cents (by quantity when every part costs $0.00). Each part's sell price is its share divided by its quantity. No tier, Default or price from before tiers prices those parts, and their pricing source is Fixed line total. The split is worked out again whenever a part is added to or removed from the line, or a part's cost or quantity changes, so adding a part lowers the others' prices. For example, a $50.00 parts amount with two parts costing $30.00 and $10.00 prices them at $37.50 and $12.50. A part added to such a line gets its share as its sell price. When the line's labor takes the whole fixed total, the parts amount is $0.00 and every part's sell price is $0.00. The part dialog then also shows today's note, "Parts portion is $0. Parts aren't billed separately on this line. Increase the line's Parts Portion to charge for them.", unchanged. Sales By Tier reports the amount its S1-E4 sets out in its Fixed line total row. The split at invoicing is recorded, so reports and credits always read the same split. On the Lines tab, each of the line's part rows shows its sell price as its price and its share as its Total, before and after invoicing, so the rows add up to the parts amount. The part dialog's note on such a part reads "The customer pays this line's fixed total. Each part's price is its share of the parts amount." Prices are per unit, so the leftover cents go on the part with a quantity of 1 that has the largest share (on a tie, the first of them on the line), or on the line's labor when no part has a quantity of 1, as today; the line's parts then come to less than its parts amount by those cents.
- S10-R14: A work order or Part Sale keeps the tier its customer had for that channel when it was made, even if that tier is archived later. Every part added to it is priced by that tier's current rules; receiving follows S11-R9. A work order or Part Sale already open on release day was made before tiers, so it keeps Default for both channels, whatever tier its customer is later put on; to use the customer's tier, the advisor splits the lines onto a new work order or Part Sale (S11-E6). Moving the customer to another tier affects only work orders and Part Sales made afterwards, or made by splitting (S11-E6). Changing the customer on a work order or Part Sale doesn't change its tier either: new parts keep being priced by the tier it was made with (S14-R3). An invoiced or paid work order takes no new lines, as today (SV-7771). New work goes on a new work order, priced by the customer's current tier.
- S10-R22: When a cost is typed on a work order part line, the sell price fills in as quickly as today (about 0.3 seconds) at the largest client's size: about 270 categories, 10 tiers and 20 cost ranges. Settings actions (Set Rule on a tier's page, Change All) have no speed target.

Negative Cases:

- S10-N1: If the part has no cost (empty, $0.00 or below), no rule prices it: the sell price is $0.00 and no + $ amount is added. This is today's behavior for a part added with no cost, and it now also applies when the cost of a part already on a line is edited to $0.00, which today keeps the old sell price. The line is logged under the work order's tier (Default included) at $0.00, so Priced by and the details name that tier. It is priced by its rule once its cost is entered or it is received (S11-R1, S11-R9). This applies only where a tier or Default would price the part: a Fixed price, a typed (Manual) price and a fixed line total stand when the part has no cost, as today. A part with no cost on a canned line is the exception (S11-E8).
- S10-N2: If the user lacks 'See Financial Data', the price, margin, Manual icon, Priced by column and details are hidden, as prices are today.

Edge Cases:

- S10-E2: If a rule gives a price below cost (for example a deep % Off on a cheap part), the price stands. The margin shows negative, as a manual price below cost does today. No approval step is added; the matrix warns about it beforehand (S15-R5).
- S10-E3: If two admins change a matrix while a part is being priced, the part uses the configuration saved at the moment it is priced.
- S10-E4: Fee and diagnostic lines that are labor (time at a labor rate, such as a service call, travel or a diagnosis) are not priced by tiers.
- S10-E7: A fee entered as a part (shop supplies, a fuel surcharge, a card fee) is a part like any other. A fixed sell price keeps it fixed (S10-R1). Otherwise, the customer's tier prices it by its category. No outreach is planned to clients with fee parts that have no fixed sell price; a client who sets up tiers owns the change to those fees' sell prices. About 1,500 fee part lines a quarter, across 69 clients, have no fixed sell price.
- S10-E5: An internal customer is priced like any other customer. A tier whose columns are cost + 0% markup or cost + $0 sells parts at cost, and the line shows that tier as its source. There is no separate internal price path in the pricing order ([SV-9414](https://shopview.atlassian.net/browse/SV-9414)). Parts priced at cost this way move as normal. How a customer or work order is marked internal belongs to the Internal Work Orders PRD.
- S10-E6: On a fixed-total line, a part's sell price can't be typed, as today. Changing a part's cost never changes the fixed total. Tiers never change a fixed total or its parts amount.
- S10-E8: Same as previous tier skips archived tiers. An archived tier on Same as previous tier, pricing a part added to an open work order or Part Sale that keeps it, follows the tier it followed when it was archived, at that tier's current rules. If that tier is archived later, it keeps following it; if that tier is deleted, it follows the tier the deleted one followed. Same as previous tier follows the tiers' order, so a chain always ends at Default.

Error Handling:

- Not applicable: pricing runs when a part is saved on a line, whose errors are the line's own, as today.

### Story 11: When a part is priced again

As a service advisor, I want to know which changes reprice a part so that prices on a job don't change behind my back.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-8021ec9b1d38), Page 11, screens 11.1–11.12 Jira: [SV-11700](https://shopview.atlassian.net/browse/SV-11700) Form factor: Mobile-optimized: the phone part request follows the same rules.

Prerequisites:

- The part is on a work order or Part Sale that is not invoiced.

Requirements:

- S11-R1: A part is priced when it is added with a cost, or when its cost is first entered.
- S11-R2: Changing the cost of a priced part recalculates its sell price and margin with the rule that applies at that moment, as today, and records what priced it again. Only a Fixed price is kept. In Edit Part Request on an ordered part, the sell price and margin recalculate as the cost is typed. A cost changed from a vendor invoice or an order item doesn't reprice the line (S11-R10).
- S11-R16: Entering or changing the cost replaces a typed sell price with the calculated one, as today, except a cost changed to $0.00, which keeps the typed price (S10-N1). This includes a Manual price, and a sell price typed while the part had no cost ([SV-10594](https://shopview.atlassian.net/browse/SV-10594), out of scope).
- S11-R12: The cost can be re-entered only on:
    - a special-order or catalog part not yet received;
    - a Part Sale's special-order or catalog part not yet received, until the Part Sale is invoiced.

  It can't be re-entered on inventory parts (on a Part Sale too), found parts, received parts (on work orders and Part Sales) or invoiced work orders, as today. Engineering confirms this for received parts. Re-entering the cost reprices the line even when the amount is the same.
- S11-R3: Changing the part's category recalculates it the same way, using the new category's matrix. This includes a received part, whose category can still be changed; today a category change reprices only from the part dialog, at the Default price.
- S11-R4: Changing the quantity keeps the unit sell price.
- S11-R5: Typing a sell price or margin that differs from the calculated one makes the line Manual. Typing the same price does not. A Manual price stays when the quantity changes or the cost is changed to $0.00 (S10-N1), but not when the cost changes to any other amount or the category changes (S11-R2, S11-R3). Clearing the sell price restores the fixed or calculated price.
- S11-R6: Parts already on a work order or Part Sale keep their prices. These never reprice them:
    - changes to tiers, matrices, rules or categories' matrices, Set Rule on a tier's page, Change All, the Part Sale switch and deleting a matrix;
    - moving the customer to another tier;
    - changing the customer on the work order or Part Sale.

  A line whose cost can't be re-entered keeps its price unless its category changes (S11-R3) or it is received at a new cost (S11-R9), which uses the tier the line recorded, never the customer's current tier. A user reprices one line on purpose by removing and re-adding the part (which prices it by the work order's tier, S10-R14), by re-entering its cost where it can be edited (S11-R12), or by typing a price (Manual, S11-R5). Splitting lines onto a new work order or Part Sale prices them by the customer's current tier (S11-E6), and moving a part to another work order or Part Sale prices it by that one's tier (S11-E9); nothing else reprices a whole work order in this release. Removing a fixed line total prices the line's parts again at their current cost by S10-R1 (a Fixed price first, then the work order's tier), as if added there, parts priced before release included; Priced by then shows what priced each part.
- S11-R7: Every way a part line is created is priced by the order in S10-R1, once it has a cost:
    - adding a part on a work order or Part Sale (the inline Add Part row, catalog search);
    - the part request modal;
    - a technician adding a part (Tech View, the phone part request);
    - canned lines, including canned lines added by Maintenance Reminders ([SV-10561](https://shopview.atlassian.net/browse/SV-10561)). Every part on a canned line, inventory, catalog or special-order, is priced when the canned line is added, by the work order's tier (S10-R14), like any part (an inventory part already is today, from its Fixed price or the matrix, never the canned line's saved price), with two exceptions: when that tier is Default, a special-order or catalog part comes in at the sell price saved on the canned line, as today,, and records Default, so Priced by and Sales By Tier show Default and its details name the canned line (S12-R12); and a part with no cost (S11-E8). The canned line's labor isn't repriced;
    - inspections;
    - ShopCoach.

  Changing the customer keeps the work order's tier (Story 14). Engineering confirms each path in the tech plan. A path that prices differently is listed here as an exception, never left out silently. Imported invoices and the Open API create no part lines, so nothing here prices them and they have no price details.
- S11-R14: Approving an estimate creates no part lines and reprices nothing. An estimate is the work order itself, so its parts keep the prices they were given when added (S11-R6).
- S11-R8: Replacing the part on a line prices it fresh from the new part, as today.
- S11-R9: Receiving a part at a cost is handled by what priced it:
    - a part received with its first cost is priced then by the work order's tier, Default included, as entering the cost does (S11-R1, S11-R16). This includes a price typed before the part had a cost and a canned line's saved price (S11-E8); today receiving keeps that price;
    - a price from Default, a line priced before tiers, or a canned line's saved price on a Default work order, received at a different cost, keeps its margin, as today (SV-9965);
    - a price from any other tier received at a cost different from the one it was last priced from (even when the order item's cost was corrected first, S11-R10) is priced again from the matrix at that tier's current rules, archived or not, as a cost edit does (S11-R2), which corrects parts ordered at a placeholder cost such as $0.01. It uses the customer and tier recorded on the line, never the customer's current tier, and the line keeps them; its details show the rule and cost used at receipt. The exception is a part received at $0.00, which keeps its price, as today (SV-9260);
    - a Manual price received at a different cost keeps its margin, as today (SV-9965). Example: $2.00 → $3.00 on a $4.00 part becomes $6.00;
    - a Fixed price or a fixed line total doesn't change (S10-E6).

  Parts already received keep their prices, except when split onto a new work order or Part Sale (S11-E6) or when their category changes (S11-R3). Example: a work order opened before release, or before its customer moved to Tier 2, has parts priced by Default (or before tiers); received later at a new cost, they keep their margin and stay Default, not Tier 2. To get Tier 2 prices, the advisor splits the lines onto a new work order (S11-E6).
- S11-R15: The receive window says nothing about tiers. Its 6-second notice reads "Updating the cost also updates the sell price.", replacing today's "Updating the cost also updates the sell price to keep the margin.", which isn't true for a tier-priced line.
- S11-R10: A cost changed from a vendor invoice edited after receiving, or from an order item before receiving, updates the line's cost. The line keeps its sell price and pricing source, as today, so its margin changes. To reprice before receiving, the advisor types the price or removes and re-adds the part; receiving then reprices a line priced by a tier other than Default (S11-R9); the cost of a received part can't be re-entered (S11-R12). Invoiced and paid work orders aren't updated, as today. A part never priced from a cost is still priced when it is received (S11-R9); a line priced before release keeps today's behavior.

Negative Cases:

- S11-N1: No rule or tier reprices a part on an invoiced work order or Part Sale. Reopening it keeps its prices. A sell price typed on an invoiced work order works as it does today. Part Sales stay locked once invoiced, as today. A credit or return uses the original invoiced price.
- S11-N2: If the part has a fixed sell price, cost and category changes don't change its price ([SV-7160](https://shopview.atlassian.net/browse/SV-7160), [SV-5744](https://shopview.atlassian.net/browse/SV-5744)).
- S11-N3: A returned special-order part gets a fixed sell price only when its price was typed by hand. A Manual line, or a line priced before release, keeps today's rule: a fixed price unless it equals the matrix price. A line priced by a tier, by Default, by a fixed line total or at a canned line's saved price gets no fixed price, so a part returned with no Part Library entry, which becomes a new Uncategorized part, sells at its matrix price.

Edge Cases:

- S11-E2: Nothing sets a warranty part's price to $0 by itself, and marking a part as warranty doesn't change its price ([SV-10037](https://shopview.atlassian.net/browse/SV-10037)). The advisor types $0, so the line is Manual and shows the Manual icon (S12-R10). This is intended: it lets a reviewer ask whether the job was warranty work, since ShopView has no warranty work order type. The part keeps its recorded cost.
- S11-E8: A catalog or special-order part with no cost on a canned line comes in at the sell price saved on the canned line, as today, and keeps it until its cost is entered or it is received; then the work order's tier prices it (S11-R1). Until then it records the work order's tier (Default included), as a part with no cost does (S10-N1), and its details say "Saved price from canned line \<canned line\>. Priced by \<tier\> when its cost comes in."
- S11-E7: A found part can't take a cost (the cost field is off, as today), so no tier or Default prices it. Its sell price is typed, and it shows as Manual.
- S11-E5: A negative sell price can still be typed on the Parts tab and in the part dialog, as today; it is a Manual price. The inline Add Part row blocks it ("Sell price cannot be negative." when Save is clicked), as today. Tiers never produce a negative price ([SV-6146](https://shopview.atlassian.net/browse/SV-6146)).
- S11-E6: Splitting a work order moves the chosen lines, labor and parts together, to a new work order with a new number for the same customer and asset; a Part Sale is split by its parts the same way. The new work order or Part Sale takes the customer's current settings, including their current tier for that channel (S10-R14), and its parts are priced again by S10-R1 as if added there. Lines left behind keep their prices. The split screen and its steps are unchanged from today. A moved line with a Manual price, a fixed price, a fixed line total or a canned line's saved price keeps it, since those come before the tier (S10-R1). Every other moved part, received or not, is priced again by the new work order's or Part Sale's tier at the cost on its line (S11-R9).
- S11-E9: Moving a part to another line on the same work order keeps its price and Priced by. Moving it to another work order or Part Sale prices it again by S10-R1 at the cost on its line, received or not, by that work order's or Part Sale's tier; a Manual price, a fixed price or a canned line's saved price is kept, as on a split (S11-E6). A canned line part with no cost keeps its saved price and records the new work order's or Part Sale's tier and customer: Priced by, its details and Sales By Tier name that tier until its cost comes in (S11-E8). A fixed line total stays with its line. A part moved off it to a line without one is priced like any other moved part: on another work order or Part Sale it is priced again by that tier; on the same work order it keeps its price and Priced by shows the work order's tier, since it is no longer on a fixed line total. A part moved onto a line with a fixed line total takes its share of that line's parts amount (S10-R13), and the parts left on its old fixed-total line are split again.

Error Handling:

- Not applicable: repricing happens inside line edits, whose errors are the line's own, as today.

### Story 12: Seeing what priced a part

As an owner, I want to see what priced any part, then and later, so that I can answer "why was this invoice priced like this?"

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-af2bd1dfafce), Page 12, screens 12.1–12.14 Jira: [SV-11701](https://shopview.atlassian.net/browse/SV-11701) Form factor: Desktop and tablet for the Priced by column and the price details. Neither shows on a phone in this release.

Prerequisites:

- The user has 'See Financial Data' (S10-N2).

Requirements:

- S12-R1: On work order and Part Sale lines, every sell price that has a pricing source (Default, tier, fixed price, fixed line total, Manual, and lines priced before the release) opens its price details: there is no icon to hover. The price can be reached by keyboard. These lines are the work order Parts and Lines tabs and the Part Sale parts table.
- S12-R10: A gray Manual icon always shows beside a Manual price, and only there; its screen reader name is "Price typed by hand: see details". A customer change, a tier change, a fixed price and a fixed line total show no icon, and their details explain them (S12-R12, S12-R17).
- S12-R2: Hovering the price on desktop, or tapping it on a tablet, opens the price details. With the cursor in the price box, Alt+Down opens them; typing still edits the price. They show these rows, leaving out any that don't apply to the pricing source (a Manual, Fixed price, Fixed line total or Before tiers price, or a Default price that kept its margin when received (S11-R9), has no tier, matrix, rule or Default price):
    - the pricing source;
    - the tier name;
    - the matrix, with its side in brackets ("Stop 40 (Work Order Matrix)" or "Stop 40 (Part Sale Matrix)"; on a Part Sale whose matrix has no separate Part Sale pricing, "Stop 40 (Same as work orders)"), and the rule (for example "25% margin"). The cost range isn't shown;
    - the cost used;
    - the sell price;
    - when it was priced;
    - for % Off or $ Off, the Default price it was taken from;
    - where the part came from: "Inventory, bin \<bin\>" for an inventory part, with the bin or bins it was picked from once picked ("Inventory, bins E-11, E-12") and its default bin before (today the part number's hover shows "Inventory" with no bin), or "\<vendor\> - \<vendor bill #\>" for a special-order part, as the part number's hover shows today. A part with neither, such as a quick-added part with no vendor, has no line for it.

  Focus returns to the price when they close.
- S12-R18: When the tier was priced as Same as previous tier, the details say so and name the tier whose rule was used: "Fleet is the same as the previous tier, Wholesale, in Brakes."
- S12-R12: In these cases, the price details say more:
    - a fixed line total: the line's fixed total and its parts amount, for example "Part of a fixed line total of $450.00 (parts $210.00)";
    - a line priced by a tier or Default on a work order or Part Sale whose customer is now on a different tier from the one it keeps (the customer moved tiers, or the customer was changed, S14-R3): "Priced by Fleet, this work order's tier. Bob's Towing is on Wholesale. Split the lines onto a new work order to price them by Wholesale.", except a canned line's saved price, which a split keeps (S11-E6). On a Part Sale: "Priced by Fleet, this Part Sale's tier. Bob's Towing is on Wholesale. Split the lines onto a new Part Sale to price them by Wholesale." A line priced for an earlier customer shows "Priced by Fleet for Acme Freight" (S12-R17) first, then this text;
    - a canned line's saved price on a work order or Part Sale whose tier is Default (S11-R7): "Saved price from canned line \<canned line\>.";
    - a Default price that kept its margin when received at a new cost (S11-R9): "Kept its margin when received at $60.00.";
    - a line priced before the release: "Priced before tiers", with what the line recorded (S12-R6).
- S12-R3: The work order Parts tab and the Part Sale parts table get a Priced by column after Sell Price. It shows the pricing source in words, with the Manual icon for a Manual price; hovering or focusing it opens the price details too. The work order Lines tab opens the details from its part rows' prices but has no Priced by column. A core charge row shows nothing under Priced by, and its price doesn't open the price details; tiers don't price cores.
- S12-R4: When a part is priced, the line records what the details show (S12-R2, S12-R12, S12-R18), its pricing source (Fixed line total included) and the customer it was priced for. Who typed a Manual price is in the audit log; the price details don't show it.
- S12-R15: The line records the tier itself, as well as the name it showed. So Sales By Tier groups a renamed tier under its current name.
- S12-R19: A line priced through Same as previous tier records the work order's tier as its pricing source and the tier whose rule was used as a detail. Priced by, Sales By Tier and the delete check in S2-R8 use the work order's tier.
- S12-R17: A line kept through Change Customer says so in its details, for example "Priced by Fleet for Acme Freight". When the new customer is on a different tier, the S12-R12 text follows it.
- S12-R5: Renaming, editing, archiving or deleting a tier, matrix, rule or category later never changes what a line recorded. After a tier is renamed, the Priced by column shows its current name. The price details show the name it had when the part was priced, followed by the current name, for example "Fleet (now Fleet Plus)". A renamed matrix shows the same way ("Stop 40 (now Stop 45)"). Default always shows its current name (S4-R15).
- S12-R6: Lines priced before the release never show the Manual icon; their details read "Priced before tiers". Reports show them as "Before tiers".
- S12-R7: The Priced by column and the price details show no part status, such as "Received". The Parts and Lines tables keep today's status.
- S12-R8: While a part is being added (the inline Add Part row), no pricing source shows. The price details and the Manual icon appear once the part is saved.
- S12-R9: The Priced by column is read-only: nothing reprices a line from it.
- S12-R20: The work order Parts tab gets the Part Sale parts table's layout ([SV-11631](https://shopview.atlassian.net/browse/SV-11631)), so the two tables look and work the same: every field is one compact line with no label inside the box, and all rows are the same height; no value is cut off: Part Number, Qty, Cost, Core, Sell Price and Margin show in full, up to $9,999.99 and a 12-character part number, with no "…"; Description, Category and Vendor end in "…" only when they don't fit, with the full value on hover; Cost shows 2 decimals unless it's being edited, and Margin reads "27.00%"; when the sell price is $0.00 there is no margin to work out, so Margin shows "—" on the Parts tab and the Lines tab alike, for example a part at $0.00 cost and $0.00 sell (S10-N1); the "Quantity" header reads "Qty"; the Requested At column moves into the avatar hover ("Requested by \<name\> on \<date\>"); the Fees & Discounts column shows only when a row has a fee or discount; the Actions column stays pinned on the right, as on Part Sales; on phones, no column is pinned. Priced by sits after Sell Price on both tables (S12-R3). The work order Parts tab gets no checkbox column. Column order, stored values, totals and Pick, Receive and Order work as today; delete, Return and the ⋯ menu follow S12-R21. Replaces [SV-8096](https://shopview.atlassian.net/browse/SV-8096) and [SV-4636](https://shopview.atlassian.net/browse/SV-4636).
- S12-R21: The work order Parts tab's Actions column works like Part Sale's. Each row keeps its Pick, Receive or Order button, as today. A trash icon deletes a part that is In Stock, Quoted or Awaiting (ordered, not yet received), a part waiting to be ordered (it shows the Order button), or a found part, with no confirmation, as on Part Sales. A Requested part, on a line still waiting for authorization, can be deleted the same way. It doesn't show on received parts, cores, or an invoiced or paid work order. A Return icon on a received part starts the return, as the Lines tab's Edit Part does today. The ⋯ menu offers Add Part Fee / Discount and Move, as on the Lines tab's row menu today. Core rows show no actions. Delete uses the same permission as deleting a part from the Lines tab today; the other actions keep today's work order permissions. Both action cells stay pinned on the right, as on Part Sales.

Negative Cases:

- S12-N2: A part with no cost priced at $0.00 (S10-N1) opens price details for the work order's or Part Sale's tier at $0.00, with no Manual icon. A sell price typed on a part with no cost shows as Manual until its cost is entered or it is received (S11-R16, S11-R9), as a found part's typed price does (S11-E7).
- S12-N3: Nothing about what priced a part shows on the customer's invoice, the estimate, the work order printout, a PDF or in the customer portal in this release.

Edge Cases:

- S12-E1: On a tablet a tap on the price opens the details (S12-R2); a tap elsewhere closes them.

Error Handling:

- If the price details fail to load, the popover shows "Ooooops! An error occurred" with Try again.

### Story 13: Part Sales

As a parts counter person, I want a customer's Part Sales pricing to come up on its own so that I can quote quickly.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-a3a46c0c684b), Page 13, screens 13.1–13.4 (the Part Sale Matrix screens are on page 3) Jira: [SV-11702](https://shopview.atlassian.net/browse/SV-11702) Form factor: Desktop; Part Sales follow today's form factor.

Prerequisites:

- The part is on a Part Sale with a customer.

Requirements:

- S13-R1: Parts on a Part Sale are priced by the customer's Part Sales tier when the Part Sale was made (S10-R14), from the Part Sale Matrix side of the matrix when that side is on and its Work Order Matrix side when it is off (S10-R18). A customer whose Part Sales tier was never changed is priced by Default (S9-R2). The Priced by column and price details work as on work orders (Story 12).

Negative Cases:

- None beyond S10-N1 and S12-N2 (a part with no cost).

Edge Cases:

- S13-E1: Change Customer on a Part Sale already ships ([SV-8105](https://shopview.atlassian.net/browse/SV-8105)). With this release, it works as on a work order: parts already on it keep their prices (S11-R6), and the same notice shows (Story 14).

Error Handling:

- Not applicable beyond Part Sales' own errors, as today.

### Story 14: Changing the customer on a work order

As a service advisor, I want to know when parts were priced for a different customer so that I can fix them on purpose.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-8c831c79f94e), Page 14, screens 14.1–14.8 Jira: [SV-11703](https://shopview.atlassian.net/browse/SV-11703) Form factor: Desktop; follows today's Change Customer form factor.

Prerequisites:

- The work order is not invoiced and has no deposits.

Requirements:

- S14-R2: Changing the customer never reprices parts already on the work order (S11-R6). After the change, a warning banner shows only when the new customer's tier differs from the work order's tier, the same test as the amber note (S14-R5). When the tiers match, no banner shows. The banner is saved with the work order or Part Sale, not in the browser: every user with 'See Financial Data' sees it on any device until someone closes it. Closing it hides it for everyone, and a later Change Customer replaces it. The toast "Customer changed to \<name\>" shows after every change. Today nothing is shown. The banner's line count is the part lines whose pricing source is a tier or Default and whose recorded customer is the previous customer; Manual, Fixed price, Fixed line total and Before tiers lines don't count. Users without 'See Financial Data' don't see the banner (S16-R5). Those lines show no Manual icon (S12-R10); their price details name the customer they were priced for (S12-R17).
- S14-R6: The banner reads as follows. On a Part Sale, "work order" reads "Part Sale". The tier is named only when every counted line shares it.
    - Counted lines share a tier: "3 lines on this work order were priced at Default. New parts will also use Default, not Acme Freight's Fleet Plus. To use Fleet Plus, split the lines onto a new work order."
    - 1 counted line: "1 line on this work order was priced at Default. New parts will also use Default, not Acme Freight's Fleet Plus. To use Fleet Plus, split the line onto a new work order."
    - Counted lines priced at more than one tier: "3 lines on this work order were priced at other tiers. New parts will use Default, not Acme Freight's Fleet Plus. To use Fleet Plus, split the lines onto a new work order."
    - No counted lines: "New parts on this work order will use Default, not Acme Freight's Fleet Plus. To use Fleet Plus, split this work order."
- S14-R3: Changing the customer changes who is invoiced, not the work order's tier. New parts added after the change are priced by the work order's tier, as they would have been before the change (S10-R14). To price parts by the new customer's tier, the advisor splits the lines onto a new work order (S11-E6).
- S14-R4: On a work order, the Change Customer dialog's grey caption "Existing notes, assets, and lines stay on the work order; only the customer and contact are updated." becomes "Notes, lines and the asset stay on this work order. The asset is also added to Acme Freight's assets and stays on Northway Haulers' assets. Nothing changes on their other work orders.", naming the new customer, then the old one; "the new customer" and "the old customer" may stand in for the names. Today the change already adds the asset to the new customer and keeps it on the old one (SV-13787). The Part Sale caption stays as today. The dialog also adds "Parts already on the work order keep their prices, and new parts keep this work order's pricing." On a Part Sale it adds "Parts already on the Part Sale keep their prices, and new parts keep this Part Sale's pricing."
- S14-R5: When the new customer's tier differs from the work order's tier, an amber note in the dialog names both, for example "This work order keeps Default pricing. Fleet Plus applies to new work orders, or split this one to use it." On a Part Sale: "This Part Sale keeps Default pricing. Fleet Plus applies to new Part Sales, or split this one to use it." Red is not used. Users without 'See Financial Data' don't see the note (S16-R5).

Negative Cases:

- S14-N1: Changing the customer is blocked while deposits exist, as today.

Edge Cases:

- S14-E1: Changing to a customer on the same tier shows no amber note in the dialog and no banner after the change, only the toast; the lines still record the customer they were priced for.

Error Handling:

- Change Customer's failures read exactly as they do today.

### Story 15: The below-cost warning in the matrix

A tier rule can sell a part below its cost. This story warns about it; it is the only warning in the matrix.

As an owner, I want to see where my matrix sells a part for less than its cost so that I can fix my rules if I didn't mean it.

Design: [Tiered Pricing design canvas](https://claude.ai/artifact/A3NtAX9CHJCD87SXDTn9AE?sk=z3YP2vy3EJhhhP_Dr9mV0Q#page-a00d2d793486), Page 15, screens 15.1–15.2 Jira: [SV-11708](https://shopview.atlassian.net/browse/SV-11708) Form factor: Desktop only by rule (the matrix grid is a settings screen).

Prerequisites:

- The user is viewing or editing a matrix (S16-R5).

Requirements:

- S15-R5: A value, in Default's column or a tier's, whose rule would sell a part for less than its cost at any cost in its range shows the standard warning icon (a triangle) to the right of the value, in view and in edit. For the last, open range, costs up to ten times its start or $10,000, whichever is higher, are checked. The icon's tooltip reads "\<tier\> would get a \<$cost\> part for less than it cost you.", where \<$cost\> is the lowest cost in the range at which the rule sells below cost. Example: in a $0.00 to $100.00 range where Default is Cost + $10 and Fleet is 20% off, a $40.03 part sells for $40.02 (20% off $50.03), so the tooltip reads "Fleet would get a $40.03 part for less than it cost you." The warning is always on, in every matrix and on both sides; there is no setting to turn it off.
- S15-R2: The warning never blocks saving and never changes a price.
- S15-R3: The warning updates as the grid is edited, so the client sees it disappear when they fix the rule.

Negative Cases:

- S15-N3: A cell that says "Uses previous tier" shows no below-cost warning of its own; the column it uses carries it.
- S15-N4: A price exactly at cost (0% markup, + $0.00) doesn't warn, so a 0% rule used on purpose for internal or at-cost tiers never warns; a deeper discount below it does.
- S15-N5: A range that sells a part that costs more for less than a part in the range before it shows no warning.

Edge Cases:

- None beyond S15-N3 to S15-N5.

Error Handling:

- Not applicable: the warning is calculated on screen and saves nothing.

### Story 16: Who can do what

As an owner, I want pricing settings protected by the permissions I already manage so that only the right people can change prices.

Design: No screens (permissions) Jira: [SV-11705](https://shopview.atlassian.net/browse/SV-11705) Form factor: Not a screen.

Prerequisites:

- None beyond each screen's own.

Requirements:

- S16-R6: The permissions in section 4 (Permissions) govern every new screen, and no new permission appears in settings. Any internal check engineering adds requires both 'Settings — Parts' and 'See Financial Data' wherever S16-R5 does.
- S16-R2: Controls a user may not use are hidden, not greyed, as today; for example, without 'Customers — Create & Edit' the customer page has no edit pencil. A user who can see a page but not change it sees it read-only, with no Edit, Save or New buttons.
- S16-R4: Seeing a customer's tiers needs only the customer permissions, never 'Settings — Parts':
    - 'Customers — Create & Edit' lets a user view and change the customer's tiers in Edit Customer and New Customer, even without 'Settings — Parts' (Settings › Pricing is then hidden, S16-N1);
    - 'Customers — View' with 'View and Manage AP/AR Data' shows the customer's tiers read-only, in the customer card's pricing section.
- S16-R8: The Categories page's pricing columns, its matrix grid and every edit to a matrix need 'Settings — Parts' and 'See Financial Data'. Without 'Settings — Parts', there is no Categories page, as today.
- S16-R5: Viewing and editing tiers, matrices, the Price Part Simulator and category pricing needs both 'Settings — Parts' and 'See Financial Data'; so does the Audit Log (S19-R21). Every permission rule in this PRD is enforced, not only hidden: an action a user isn't allowed to take is refused however it is attempted. Without 'See Financial Data', price details and the pricing source are withheld the same way line prices are today.
- S16-R11: A user with 'Settings — Parts' but not 'See Financial Data' sees no tiers, matrices or simulator: Settings › Pricing shows only the Fixed Rules tab. A link to a tier, New Tier, a matrix or New Matrix shows "Access restricted", as in S16-N1. (Today Settings › Pricing needs only 'Settings — Parts'.) The Categories page shows only the Category column. New Category and a category's page show no Pricing Matrix field and no grid, and a new category uses the General Matrix.
- S16-R7: Sales By Tier and Sales By Category are the one exception to withholding (S16-R5). Like every report, they show to users with 'Reports — Page Access', and show their costs and margins to all of them, as Sales by Customer does today.

Negative Cases:

- S16-N1: Without 'Settings — Parts', the Parts group in Settings is hidden. A link to Pricing shows "Access restricted" with "Looks like you don't have access to this page. Reach out to your administrator to request access." and Go to home.
- S16-N4: A technician without 'See Financial Data' can still add parts. They are priced by the customer's tier without the technician seeing the price. Likewise, a user without 'See Financial Data' can split a work order or Part Sale or change a part's category: the moved or recategorized parts are priced again by the rules (S11-E6, S11-R3), since no typed price is involved.
- S16-N5: Changing a customer's tiers from Settings (Manage Customers) needs 'Settings — Parts', 'See Financial Data' and 'Customers — Create & Edit'. With 'Settings — Parts' but not 'Customers — Create & Edit', the user manages tiers and matrices, but a tier's Customers tab is read-only, and Manage Customers is hidden.

Edge Cases:

- S16-E1: A user with 'Settings — Parts' but not 'Customers — View' doesn't see a tier's Customers tab. When they archive or delete a tier with customers, the dialog gives the count instead of the names: "12 customers are on Fleet. Someone who can manage customers moves them first."

Error Handling:

- An action refused by the server for a missing permission shows "Access restricted", as today.

### Story 17: Reports and totals stay consistent

As an owner, I want every total in ShopView to add up from the prices on the lines so that tiers never create a second version of the numbers.

Design: No screens; the reports are in the Sales By Tier PRD Jira: [SV-11706](https://shopview.atlassian.net/browse/SV-11706) Form factor: Desktop only by rule (reports).

Prerequisites:

- Reports need 'Reports — Page Access', as today.

Requirements:

- S17-R1: Work order and Part Sale Stats, invoice totals and taxes calculate from the saved line prices, as today.
- S17-R2: Sales By Tier and Sales By Category, new reports with their own PRD, show parts sales and profit by what priced each line and by category. They sit under Reports › Parts and ship in the same release as this PRD. They group each line by what it recorded (S12-R4, S12-R6). Their rows, columns, filters, permission and exports are in the Sales By Tier and Sales By Category PRD.
- S17-R5: Sales By Tier and Sales By Category show Parts Invoiced, Parts Credits and Parts Net. Only customer credit memos with part lines count, such as Part Sale returns: each credit line that names a part line counts before tax, after any restocking fee, on the date the credit was created, in the credited line's tier or category (S11-N1). A credit with no part lines (goodwill, an overpayment, a fee or a write-off) isn't in these reports; it still shows in Sales and Sales by Customer. The full rule is in the Sales By Tier PRD (S1-E8).
- S17-R3: Sales and Sales by Customer are unchanged.

Negative Cases:

- S17-N1: None. Totals only read saved prices, so there is nothing to refuse.

Edge Cases:

- S17-E1: A customer Fees & Discounts entry (for example a 5% military discount) applies at the end of the work order, after tier pricing, as today. The price details explain the line's unit sell price before that discount.

Error Handling:

- Not applicable: totals and reports behave as today.

### Story 18: Accounting and QuickBooks receive the right figures

As a bookkeeper, I want invoices to reach accounting and QuickBooks with the prices the customer was charged so that the books match the invoices.

Design: No screens Jira: [SV-11707](https://shopview.atlassian.net/browse/SV-11707) Form factor: Not a screen. Trigger: When an invoice is created or synced from a work order or Part Sale, as today. Source: the line prices set by Story 10 (S10-R1) and what each line records (S12-R4).

Prerequisites:

- The QuickBooks integration or ShopView accounting is set up for the client.

Requirements:

- S18-R1: Each part line is sent with its sell price exactly as on the invoice, whatever priced it. The figures sent are unchanged in shape: no new fields, and neither the pricing source nor the price details are sent. An invoice re-synced after a tier or matrix changed sends the prices on its lines, which never change (S11-R6).
- S18-R3: Tiered Pricing changes only how ShopView calculates sell prices. It doesn't change what is sent to QuickBooks or AccountingHub, or how either books it. Today QuickBooks books part revenue by the category on the work order or Part Sale line, and AccountingHub by the catalog part's category, with a special-order part going to the default parts revenue account. Both stay as they are. Credits and refunds use the inventory part's current category, as today.
- S18-R5: An invoice already synced is not sent again because a deleted category's lines moved to Uncategorized (S8-R8). If it is re-synced later, its part revenue books to Uncategorized's QuickBooks item.
- S18-R6: Deleting a category is sent to AccountingHub the way category changes are today. An invoice already sent to AccountingHub is not sent again because a deleted category's lines moved to Uncategorized (S8-R8).
- S18-R4: The Open API is unchanged in this release. Part lines keep returning their sell price exactly as on the invoice, whatever priced it. Tiers, matrices and a line's pricing source are not exposed through the API and can't be set through it. A sell price sent when a purchase order is received through the API (SV-13771) counts as a typed price: if it differs from the calculated one, the line becomes Manual (S11-R5).

Negative Cases:

- S18-N1: If no integration is connected, nothing is sent, as today.
- S18-N2: Internal and no-charge work orders are sent as the Internal Work Orders PRD specifies; tiers add nothing to what is sent.

Edge Cases:

- None beyond S18-R1.

Error Handling:

- Sync failures behave and read exactly as they do today.

### Story 19: Shared behavior for every new page, dialog and list

As any user, I want the new screens to behave like the rest of ShopView so that nothing surprises me.

Design: No page of its own; its screens are on the other pages, marked "Also Story 19" Jira: [SV-11709](https://shopview.atlassian.net/browse/SV-11709) Form factor: Settings pages desktop only by rule; work order and Part Sale behavior mobile-optimized.

Prerequisites:

- None beyond each screen's own.

Requirements:

- S19-R1: Saving, dialogs, field messages and session expiry work as they do across ShopView today: while saving, the primary button shows a spinner and Save, Cancel and the X are disabled, so a double click can't save twice; dialogs close only with Cancel or the X; required and number fields use today's messages ("{Field} is a required field", "{Field} cannot be higher than {max}", "{Field} must be a valid number"); an expired session logs the user out with "Session expired, please log in again." and unsaved work is lost.
- S19-R13: Tiers, matrices and categories are created and edited on their own pages, never in dialogs; no matrix is edited in a dialog anywhere. Dialogs are used only to confirm, to pick customers (Manage Customers), to show the Audit Log and where today's screens already use one.
- S19-R14: Every create flow (New Tier, New Matrix, New Category) can be cancelled before it is saved, and cancelling creates nothing.
- S19-R15: The new pages show no explanatory text or help banners. Explanations (such as how a price is found) sit in short info-icon tooltips beside the item they explain, one or two plain sentences that never repeat the label. Tier names, the Cost Range header and the Part Sale switch have no tooltip. The two exceptions are the shared-matrix line above a category's grid (S7-R15) and the notice at the top of an archived tier's grid (S4-R19).
- S19-R3: Leaving a matrix page, the New Category page or the New Tier page with unsaved changes asks "Discard these changes?" (Keep Editing / Discard Changes). With no changes, it leaves straight away. On New Tier, a typed name is a change, and Cancel asks too. Switching a matrix page's tabs never asks (S3-R18).
- S19-R5: The Manual icon and the grid's warning icons have a text name for screen readers. The Priced by column and price details always name the source in words, never by color alone.
- S19-R6: Every new control is reachable by keyboard, including every grid cell in edit. Enter in the New Tier name field saves the tier.
- S19-R7: Every new page, list, tab and grid shows a loading skeleton while it loads; today, core lists show only a loading bar. The price details show the popover spinner.
- S19-R10: A failed load shows "Ooooops! An error occurred" with Try again, and keeps the search, filters, sort and page. Today, the core app shows this message only as a toast.
- S19-R8: Every change to a matrix, a tier or a category is recorded, with what changed (each value before and after), who made it, when, and for which client:
    - A matrix: created, renamed, deleted, its rules (Default's and each tier's, on either side), its categories, and the Part Sale switch.
    - A tier: created, renamed, archived, reactivated, deleted, Set Rule and its Undo, and customers added to it or moved off it.
    - A category: created, renamed, deleted, its matrix, Tax Exempt, and its QuickBooks mapping. A deleted category is recorded with its name, matrix, QuickBooks mapping and the number of parts and lines moved to Uncategorized.

  Clients see these in the Audit Log (S19-R19, S19-R21), with no new permission.
- S19-R12: A client's Audit Log keeps every matrix, tier and category change for all time, as a work order's audit log does, so a client can see what changed at any point. ShopView's own internal copy of these records follows the existing audit log cleanup (90 days today). Engineering confirms in the tech plan what ShopView's existing change log already captures for these records.
- S19-R19: Audit Log is in the three-dot menu of each matrix's page and the Matrices list, each tier's page, its row on the Tiers list and the Tiers list, and each category's page and the Categories list. It opens ShopView's existing history dialog as it is today, titled "Audit Log: \<matrix\>", "Audit Log: \<tier\>" or "Audit Log: \<category\>" for one, and "Audit Log: Matrices", "Audit Log: Tiers" or "Audit Log: Categories" for a list (every matrix's, tier's or category's changes, deleted ones included, each detail starting with its name). It keeps today's search box and columns, without the Line column, newest first, with each change in the details as "\<label\>: \<old\> → \<new\>", and Close. It loads 50 entries at a time, with more loading as the user scrolls, as today. With nothing recorded it shows "No history here. Yet." It shows every change since release (S19-R12).
- S19-R20: Audit Log events are named:
    - A matrix: "Matrix Created", "Matrix Renamed", "Matrix Changed", "Matrix Deleted", "Rule Changed", "Categories Changed", and "Tier Rule Set", "Tier Rule Undone" or "Tier Deleted" when a tier's Set Rule, its Undo or a tier's deletion changes the matrix.
    - A tier: "Tier Created", "Tier Renamed", "Tier Archived", "Tier Reactivated", "Tier Deleted", "Tier Rule Set", "Tier Rule Undone", "Customer Added", "Customer Changed", "Customer Removed".
    - A category: "Category Created", "Category Renamed", "Category Deleted", "Category Matrix Changed", "Tax Exempt Changed", "QuickBooks Mapping Changed".
- S19-R21: Opening any Audit Log (a matrix's, a tier's or a category's, or the Matrices, Tiers or Categories list's) needs 'Settings — Parts' and 'See Financial Data', like the pages it is on. A tier's Audit Log and the Tiers list's show customer names in their customer events.
- S19-R22: In every sortable list in this PRD, the first click on a number column sorts it highest first.
- S19-R23: Each save makes one Audit Log entry on the log of each record it changed, summing up that record's change: a category moved between matrices logs on both matrices and the category, and customers moved between tiers log on both tiers, and nothing is logged for edits that weren't saved. For example, one matrix save that adds a range and sets its rules reads "1 range added; rules set for Default and 5 tiers". Set Rule makes one entry on the tier's log ("Rule set in 7 matrices") and one on each matrix it changed; Undo does the same. A bulk Manage Customers save makes one entry on the tier's log ("3 customers added"). One save either adds or removes, since switching tabs clears the picks (S9-R24), so a Remove Customers save makes its own entry. A category delete makes one entry on the Categories list's log, with the number of parts and lines moved, and a Categories Changed entry on its matrix's log. A rule-type change and the values entered after it are both recorded, for example "Tier 5: rule type Margin % → % Off; 3 range values changed". A matrix Save that changes more than one kind of thing makes one entry, named "Rule Changed" when any rule or range changed (turning Part Sale pricing off and on again in one edit counts as a rule change, listed against the rules it replaced); otherwise "Matrix Changed" when the Part Sale switch changed; otherwise "Categories Changed"; otherwise "Matrix Renamed". Every other change in that Save is listed in the same entry's details, for example "Name: Stop 40 → Stop 45".
- S19-R24: Columns and fields keep their place and width when a screen changes state: a row opening or closing, a search narrowing a list, an empty list, a filter chip changing, the Add Part row opening, or a page switching between view and edit. Nothing moves sideways or down.
- S19-R18: Every search in this PRD matches a case-insensitive substring of each field it names and ignores leading and trailing spaces; results keep the list's sort. In a customer's tier pickers (S9-R30), a typed whole number matches that tier number exactly and lists it first, then the tiers whose names contain the text.
- S19-R9: Every column title, modal header, page title, tab and button uses Title Case. Articles, short prepositions and conjunctions are lower case unless they start the text, for example "Work Order Tier", "Part Sales Tier", "Manage Customers on Fleet Platinum". Sentences in messages and tooltips stay in sentence case.

Negative Cases:

- None beyond S16-R2 (read-only pages).

Edge Cases:

- S19-E2: If someone else saved first, the second save is refused and nothing is saved. Everything typed is kept. When the save became invalid (a matrix or tier name now taken, a category moved to another matrix, a tier archived), the page shows the reason inline, naming the conflict. When someone else saved the same matrix, it shows "\<matrix\> was changed by someone else. Reload to see their changes." inline, followed by a Reload text button.

Error Handling:

- If a save fails, display "Ooooops! An error occurred" with "Contact support for more information" (or the server's message), in today's error toast. The page or dialog stays open with everything typed.

## 8. User Feedback Summary

| Trigger | Message | Behavior | Story |
| --- | --- | --- | --- |
| Opening Pricing without access | "Access restricted" — "Looks like you don't have access to this page. Reach out to your administrator to request access." + Go to home | Full page | S16-N1 |
| Required or invalid field | "{Field} is a required field" / "{Field} cannot be higher than {max}" / "{Field} must be a valid number" | Inline error | S19-R1 |
| Session expired | "Session expired, please log in again." | Logged out | S19-R1 |
| Save fails | "Ooooops! An error occurred" — "Contact support for more information" (or the server's message) | Error toast; everything typed is kept | Story 19 |
| Load fails | "Ooooops! An error occurred" + Try again | In place of the list, grid or price details | S19-R10 |
| Leaving with unsaved changes | "Discard these changes?" — Keep Editing / Discard Changes | Dialog | S19-R3 |
| Audit Log with nothing recorded | "No history here. Yet." | Empty state | S19-R19 |
| New Tier | "New tiers go last, as Tier \<n\>." | Hint under the name | S2-R17 |
| Tier created | "\<tier\> created" — "It prices the same as the tier before it until you set its rules." | Success toast | S2-R29 |
| Tier name an archived tier uses | "An archived tier is called \<name\>. Rename it first." | Inline error | S2-R3 |
| Tier name a report row uses | "\<name\> is used by the reports. Choose another name." | Inline error | S2-R3 |
| Tier name taken | "A tier called \<name\> already exists" | Inline error | S2-R3 |
| Tier archived | "\<tier\> archived" — "It stays in reports. The tiers after it move up one number." | Success toast | S2-R6 |
| Tier deleted | "\<tier\> deleted" | Success toast | S2-R8 |
| Tier renamed | "Tier renamed to \<name\>" | Success toast | S2-R5 |
| Tier reactivated | "\<tier\> is reactivated. It's now the last tier, Tier \<n\>." | Success toast | S2-R26 |
| Tiers list on Archived, none archived | "No archived tiers yet." | Empty state | S2-R14 |
| Archive a tier | "Archive \<tier\>?" — "These tiers price the same as \<tier\> and will follow \<tier before it\> instead:" (only when a tier follows it, one per line) "Parts already on work orders keep their prices." | Dialog: Cancel, Archive | S2-R30 |
| Delete a tier | "Delete \<tier\>?" — the same list when a tier follows it, then "This can't be undone." | Dialog: Cancel, Delete | S2-R30 |
| Archive or delete a tier with customers | "\<tier\> Can't Be Archived Yet" (or "\<tier\> Can't Be Deleted Yet") — "\<n\> customers are on \<tier\>. Take them off or move them to another tier first, then archive it. Parts already on their work orders keep their prices." ("then delete it" for Delete); the customers, with their channels; "Remove Customers" link | Dialog: Remove Customers link left, Close right | S2-R7, S2-R12 |
| The same, without 'Customers — View' | "12 customers are on Fleet. Someone who can manage customers moves them first." | Dialog | S16-E1 |
| A tier that can't be deleted | "Can't delete \<tier\>. \<n\> open work orders, estimates or Part Sales use it." / "\<tier\> priced parts on \<n\> saved lines, so it can't be deleted. Archive it instead." (archived tier: without "Archive it instead.") | Tooltip on the grayed Delete | S2-R13 |
| Set Rule value empty or invalid | "Enter a value" / "Enter a % from 0 to 99.99" / "Enter a margin from 0 to 99.99" | Error by the bulk bar | S2-N7 |
| Set Rule | "Set \<tier\>'s Rule?" — "\<tier\> becomes \<rule\> in \<n\> matrices (\<m\> inactive), replacing what it had. Parts already on work orders keep their prices." | Dialog: Cancel, Set Rule | S2-R23 |
| Set Rule changes nothing | "\<tier\> already uses \<rule\> in those matrices" ("in that matrix" for one) | Toast | S2-R23 |
| Set Rule done | "\<tier\> set to \<rule\>" — "\<n\> matrices changed." | Toast with Undo and close; 20 seconds | S2-R27 |
| Undo done | "Undone" — "\<tier\>'s rules are back." | Toast | S2-R27 |
| Undo refused | "Can't undo: \<matrix\> was saved after this rule was set." / "Can't undo: \<matrix\> was deleted after this rule was set." | Error toast | S2-E5 |
| Grid can't be saved | Cells highlighted with a message naming the gap, overlap or bad value; "Enter a value"; "Enter an end above \<start\>"; "Use at most two decimals"; "Enter a margin from 0 to 99.99"; "Enter a % from 0 to 99.99" | Inline; Save blocked | S3-R6 |
| Matrix edit count | "No changes yet" / "\<n\> changes" | Page head, beside Cancel and Save | S4-R4 |
| Saving a shared matrix's grid | "Change Prices in \<n\> Categories?" — "The \<matrix\> matrix prices \<n\> categories:" (one per line) "Saving changes prices in all \<n\>. Parts already on work orders keep their prices." | Dialog: Cancel, Change All | S4-R16 |
| Saving the General Matrix | "Save the General Matrix?" — "This changes prices for \<n\> categories without a matrix of their own." | Dialog: Cancel, Save | S4-R18 |
| Saving a change to Default's rules | "Change Default's Prices?" — "Default's rules change, and these \<n\> tiers price from Default in this matrix, so they change too:" (one per line) "Parts already on work orders keep their prices." | Dialog: Cancel, Save | S4-R30 |
| Matrix saved | "\<matrix\> saved" — "1 change: Tier 5 is 28% margin." "Parts already on work orders keep their prices." The number is the edit bar's count; up to three items named, then "and \<n\> more". Per tier: one rule ("Tier 5 is 28% margin."), one per range ("Tier 5 is" and bullets) or "Tier 5 is multiple rules" and bullets. | Success toast | S4-R12 |
| Matrix saved by someone else first | "\<matrix\> was changed by someone else. Reload to see their changes." + Reload | Inline, with a Reload text button; nothing saved | S19-E2 |
| Matrix name too short, too long or taken | "Name must be at least 3 characters." / "Name must be 127 characters or fewer." / "A matrix called \<name\> already exists" | Inline error | S3-R18 |
| Deleting a matrix | "Delete \<matrix\>?" — "\<matrix\> prices these categories. Once it's deleted, they use the General Matrix:" (one per line) or "\<matrix\> prices no category."; "Parts already on work orders keep their prices." when it has priced parts | Dialog | S3-R9 |
| Turning off Part Sale pricing | "Turn Off Part Sale Pricing?" — "Turning off the separate Part Sale matrix will revert the pricing to the work order matrix." | Dialog: Cancel, Turn Off | S3-R27 |
| Deleting the General Matrix | "The General Matrix can't be deleted. You can edit it." | Tooltip on the disabled Delete | S3-N3 |
| Inactive matrix | "No categories use this matrix" | Tooltip on the status | S6-R1 |
| Range controls | "Remove this range"; on the last range, "Same as the rule above" | Tooltips | S3-R32, S3-R23 |
| Archived grid view | "Archived tiers can't take customers or price new work orders. Open work orders that still use this tier price new parts by its current rules, so a change here reaches them." | Notice at the top of the grid | S4-R19 |
| Default in the archived grid view | "Default prices every active customer, so you can't change it here." | Info icon tooltip beside Default's column header | S4-R32 |
| Below cost | "\<tier\> would get a \<$cost\> part for less than it cost you."; in the simulator, "Below cost." | Warning icon tooltip | S15-R5, S5-R5 |
| Price Part Simulator | "Enter a part cost to see what each tier would pay for it, and the profit you'd make." | Info tooltip on the title | S5-R1 |
| Simulator Part Cost empty, zero or not a number | "Part Cost is a required field" / "Part Cost must be more than $0.00" / "Part Cost must be a valid number" | Inline error; "—" in the table | S5-N1 |
| Matrices list, no match | 'No matrices match the search "…".' + Clear Search / "No matrices match these filters" + Clear All Filters / "No matrices match the search and filters." + Clear All Filters | Empty state | S6-R3 |
| Categories page, no match | 'No categories match the search "…".' + Clear Search | Empty state | S7-R4 |
| Edit on a category whose matrix is shared | "Can't edit here. The \<matrix\> matrix prices \<n\> categories, so edit it from the matrix." + link "Go to the \<matrix\> matrix" | Tooltip on the grayed Edit | S7-R13 |
| Category page on a shared matrix | "The \<matrix\> matrix also prices \<n\> other categories: \<A\> · \<B\>." | Line above the grid | S7-R15 |
| Part dialog, part on a line with a fixed line total | "The customer pays this line's fixed total. Each part's price is its share of the parts amount." | Note in the part dialog | S10-R13 |
| Category moved to another matrix | "\<category\> now uses \<matrix\>" — "Parts already on work orders keep their prices." | Success toast | S7-R9 |
| Duplicate category name | "A category called \<name\> already exists" | Inline error | S8-N3 |
| Category name too short | "Name must be at least 3 characters." | Inline error | S8-N3 |
| Category created | "\<category\> created" — "Priced by \<matrix\> for every tier." | Success toast | S8-R10 |
| Category renamed | "Category renamed to \<name\>" | Success toast | S8-R1 |
| Category deleted | "\<category\> deleted" | Success toast | S8-R8 |
| Pricing Matrix pick fails | "The matrix wasn't changed" | Error toast; the picker goes back | Story 8 |
| Deleting a category | "Delete \<category\>?" — "Its parts and lines, invoiced ones included, move to Uncategorized, and its QuickBooks mapping is removed. Invoices already sent aren't sent again; one synced again later books these parts to Uncategorized's QuickBooks item. This can't be undone." | Dialog: Cancel, Delete (red) | S8-R8 |
| Changing a customer's tier | "Existing work orders and Part Sales keep their prices and tier." | Line under the tier fields in Edit Customer | S9-R7 |
| Edit Customer saved with a tier change | "\<customer\> saved" — "Existing work orders and Part Sales keep their prices and tier." | Success toast | S9-R7 |
| Counter Sale customer's tier fields | "Every walk-in sale uses this tier." | Info icon tooltip | S9-R8 |
| Manage Customers saved | "\<n\> customers added to \<tier\>" — "New work orders and Part Sales use \<tier\>. Existing ones keep their prices and tier." / "\<n\> customers taken off \<tier\>" — "They're back on Default for the channels you picked. Existing work orders and Part Sales keep their prices and tier." | Success toast | S9-R23 |
| Manage Customers | "3 selected", "Select All (1,284)", "12 skipped: already on Fleet Platinum for Work Orders.", "Pick Work Orders, Part Sales or both.", "No customers picked yet.", "Adding 3 customers: 2 for both, 1 for Work Orders only." | Selection bar and footer | S9-R18, S9-R23, S9-N1, S9-E5 |
| Customer search or empty tab | 'No customer matches "…".' / "Every customer is already on Fleet Platinum." / "No customer is on Fleet Platinum yet." / "No customers on \<tier\> yet" — "Add customers to price their parts with this tier." + Manage Customers / "\<tier\> is archived" + Reactivate Tier | Empty state | S9-N6 |
| Change Customer dialog | "Notes, lines and the asset stay on this work order. The asset is also added to Acme Freight's assets and stays on Northway Haulers' assets. Nothing changes on their other work orders." (work order only); "Parts already on the work order keep their prices, and new parts keep this work order's pricing." (on a Part Sale, "Parts already on the Part Sale keep their prices, and new parts keep this Part Sale's pricing."); when the tier differs, "This work order keeps Default pricing. Fleet Plus applies to new work orders, or split this one to use it." | Caption; amber note | S14-R4, S14-R5 |
| After Change Customer, tiers differ | "3 lines on this work order were priced at Default. New parts will also use Default, not Acme Freight's Fleet Plus. To use Fleet Plus, split the lines onto a new work order." (other versions in S14-R6); same tier: no banner; toast "Customer changed to \<name\>" after every change; users without 'See Financial Data' see no banner | Warning banner on the work order or Part Sale, for every user with 'See Financial Data' until someone closes it; toast | S14-R2, S14-R6 |
| Receiving at a new cost | "Updating the cost also updates the sell price." | Receive window notice, 6 seconds | S11-R15 |
| Price details | "Fleet is the same as the previous tier, Wholesale, in Brakes." / "Priced by Fleet, this work order's tier. Bob's Towing is on Wholesale. Split the lines onto a new work order to price them by Wholesale." / "Priced before tiers" / "Part of a fixed line total of $450.00 (parts $210.00)" / "Priced by Fleet for Acme Freight" / "Saved price from canned line \<canned line\>. Priced by \<tier\> when its cost comes in." / "Saved price from canned line \<canned line\>." / "Kept its margin when received at \<cost\>." | Price details popover | S12-R18, S12-R12, S12-R17, S11-E8 |

## 9. Change Log

| Date | Reporter | Change | Notes |
| --- | --- | --- | --- |
| 2026-12-10 | Matt Barge | v0.19: QA question Q19: the Change Customer banner is saved with the work order or Part Sale, so every user with 'See Financial Data' sees it on any device until someone closes it; closing it hides it for everyone, and a later Change Customer replaces it (S14-R2, section 8). | Nebojša's Q19; Stefan V confirmed it's doable before Dec 22, Dec 10 |
| 2026-12-09 | Matt Barge | v0.19: QA answers (Nebojša, Dec 8–9): a moved canned line part with no cost records the new work order's or Part Sale's tier (S11-E9); the archived grid notice says open work orders price new parts by the tier's current rules (S4-R19, section 8); a received part's cost is locked on Part Sales too (S11-R12); changing one copied value in a Same as previous tier column counts 2 (S4-R4); New Category's crumb reads "New Category" until named (S8-R10); tier and matrix links show "Access restricted" without 'See Financial Data' (S16-R11); "Ordered" removed from the trash icon states, the part reads Awaiting (S12-R21). | QA questions Q16–Q18, Q20–Q23; Q19 (banner) waits on engineering |
| 2026-12-08 | Matt Barge | v0.18: tooltip wording before release: the Manage Customers tabs, the Cost Range header and the Part Sale switch have no tooltip (S9-R17, S19-R15, S3-R21); the simulator reads "Enter a part cost to see what each tier would pay for it, and the profit you'd make." (S5-R1); the below-cost warning reads "\<tier\> would get a \<$cost\> part for less than it cost you." (S15-R5); the archived view's Default header reads "Default prices every active customer, so you can't change it here." (S4-R32); section 8 matches. | V1 vs V2 tooltip comparison, Matt, Dec 8 |
| v0.18: S10-R13 keeps today's "Parts portion is $0" note in the part dialog. QA questions Q10–Q15 and Plan Review Q49 and Q51: a part on a line with a fixed line total is priced by its share of the line's parts amount, split again whenever a part is added or removed or a cost or quantity changes (S10-R13, S1-R3, section 8); a part moved off a fixed line total is priced like any other moved part, and one moved onto one takes its share (S11-E9); an inventory part's cost can't be re-entered on a Part Sale either (S11-R12); saving only the Part Sale switch asks nothing (S4-R30); one Manage Customers save adds or removes (S19-R23); Archive and Delete list archived tiers when their prices change (S2-R30); a sell price sent through the API at receiving counts as Manual (S18-R4). | Tiered Pricing QA drafts Q10–Q15 and Plan Review Q49 and Q51, Matt's answers, Dec 8 |  |  |
| 2026-12-07 | Matt Barge | v0.17: QA questions Q6–Q9: no matrix cell or Set Rule value accepts a negative value, so the $ Off below $0.00 block and the Set Rule $ Off, + $ and Markup % messages are removed (Story 3, S3-R6, S2-N7, section 8); the Part Sale Matrix tab shows in view only when Part Sale is on, and the switch is used only in edit, saving with Save, on every matrix and in the archived view (S3-R18, S3-R21, S3-R31, S3-R27, S3-R12, S4-R19, section 8); an invoiced or paid work order takes no new lines, as today (S10-R14). | Tiered Pricing QA drafts Q6–Q9, Matt's answers, Dec 7 |
| 2026-12-04 | Matt Barge | v0.17: the Change Customer dialog's work order caption says the asset is also added to the new customer's assets and stays on the old customer's (S14-R4, section 8). | SV-13787; Matt's message to Stefan V, Dec 4 |
| 2026-12-04 | Matt Barge | v0.17: the Change Customer banner shows only when the new customer's tier differs from the work order's tier, the same test as the amber note, and reads in plain wording (S14-R2, new S14-R6, S14-E1, section 8). Caught in the Tiered Pricing V2 review. | Fabian's Loom comment and Matt's decision, Dec 3–4 |
| 2026-12-03 | Matt Barge | v0.17: Add Range's suggested end is always a whole dollar; the next range starts $0.01 above it (S3-R16). | Stefan's QA question on Add Range, Matt's answer, Dec 3 |
| 2026-12-03 | Matt Barge | v0.17: QA questions Q1–Q4 on sv12904: a part's category is changed on its part line, before or after receiving, never on the purchase order screen (S1-R3); the After Change Customer banner's singular second line for 1 line (S14-R2); a one-rule cell on Categories has no hover (S7-R2). | Tiered Pricing QA drafts Q1–Q4, Matt's answers, Dec 3 |
| 2026-12-02 | Matt Barge | v0.17: Stefan's plan-review questions Q45–Q50: New Tier's Customers tab before Create Tier (S2-R17); New Tier asks "Discard these changes?" once a name is typed (S19-R3, S2-R17); Add Range's suggested end is double the previous range's end plus $0.01 (S3-R16); an archived tier's grayed Delete tooltip leaves off "Archive it instead." (S2-R13). | Tiered Pricing Plan Review Q45–Q50, Matt's answers, Dec 2 |
| 2026-11-30 | Matt Barge | v0.17: Stefan's plan-review questions Q42–Q44: one matrix Save's Audit Log name and details (S19-R23); a rename, category change and the Part Sale switch in the count and toast (S4-R4, S4-R12); Part Sale switched on in edit copies the on-screen Work Order grid, and a new matrix can switch it on (S3-R31); Story 3's save error matches Story 4's; Margin shows "—" at a $0.00 sell price on both tabs (S12-R20); the After Change Customer banner's second line (S14-R2); Undo's message when the matrix was deleted (S2-E5). | Tiered Pricing Plan Review Q42–Q44, Matt's answers, Nov 30 |
| 2026-11-27 | Matt Barge | v0.17: one Edit for the whole matrix page, at the top right beside the three-dot menu: it edits the name, Categories line, Part Sale switch and both tabs with one Save and one Cancel, nothing locked; no prompt on switching tabs; one count, toast and Default dialog for both tabs; a failed save saves nothing (S3-R18, S3-R21, S3-R31, S3-R27, S4-R4, S4-R12, S4-R30, S4-E3, S19-R3). | Nenad's design review, Nov 27; agreed with Stefan V |
| 2026-11-24 | Matt Barge | v0.17: Stefan's plan-review question Q41: the part dialog's note on a fixed-line-total part (S10-R13, section 8); the different-tier text isn't shown on a canned line's saved price (S12-R12); the Change Customer amber note needs 'See Financial Data' (S14-R5, section 4 Permissions). | Tiered Pricing Plan Review Q41, Matt's answer, Nov 24 |
| 2026-11-23 | Matt Barge | v0.17: Stefan's plan-review questions Q26–Q40: returned parts on lines priced before release keep today's rule (S1-R6, S1-R8); typed prices from before release are priced again on split (S11-E6, S1-R3, S1-R8); before-release lines keep today's behavior on receipt (S11-R10); new S11-E9, moving a part to another work order or Part Sale prices it by that one's tier; removing a fixed line total prices its parts again (S11-R6); the different-tier text shows only on tier and Default lines (S12-R12); a Default price that kept its margin says so (S12-R2, S12-R12); the bin shown (S12-R2); fixed-line shares on the Lines tab (S10-R13); no checkbox column on the Parts tab (S12-R20); category delete logs on its matrix (S19-R23); S1-R3 adds inventory parts with no category and four more release-day differences. | Tiered Pricing Plan Review Q26–Q40, Matt's answers, Nov 23 |
| 2026-11-20 | Matt Barge | v0.17: a core charge row shows no Priced by and no price details (S12-R3); a tier-priced part received at $0.00 keeps its price, as today (S11-R9). | Tiered Pricing Plan Review Q24–Q25, Matt's answers, Nov 20 |
| 2026-11-20 | Matt Barge | v0.17: wording brought in line with Q18–Q22: S11-R10 says a part never priced from a cost is priced when received; S1-R3 adds returned fixed-line-total parts and older part lines with no category, now priced by the General Matrix; S1-R8 item 6 and new items 13–15; S10-N1 and S12-N2 add "or it is received"; the After Change Customer message row adds the toast rule. | Tiered Pricing Plan Review Q23, Matt's answers, Nov 20 |
| 2026-11-19 | Matt Barge | v0.17: Stefan's plan-review questions Q18–Q22: S1-R3 lists a cleared sell price, a part with no cost received with its first cost, a returned part priced by Default and three category changes; receiving with a first cost prices by the work order's tier (S11-R9); new S11-N3, a returned special-order part gets a fixed price only when its price was typed by hand (S1-R6); S11-R3 describes today correctly; a user without 'See Financial Data' always gets the Change Customer toast (S14-R2). | Tiered Pricing Plan Review Q18–Q22, Matt's answers, Nov 19 |
| 2026-11-19 | Matt Barge | v0.17: "Quick Add" renamed to the inline Add Part row, as production and the parts tickets call it: Out of Scope, S11 list, S11-E5, S12-R8. | Matt, Nov 19 |
| 2026-11-05 | Matt Barge | v0.9: merged the Nov 2 direction PRD into this PRD (local draft). |  |
| 2026-11-05 | Matt Barge | v0.10: one matrix page, category pages, breadcrumbs, tier-wide Set Rule, Same as previous tier pre-fill, Part Sale switch. |  |
| 2026-11-05 | Matt Barge | v0.11: matrix Active and Inactive status, Matrices and Tiers list columns, tooltip rule. |  |
| 2026-11-06 | Matt Barge | v0.12: open-question answers: category page saves, tablet details, archived tiers kept off the Matrices list. |  |
| 2026-11-06 | Matt Barge | v0.13: Nov 6 grill: today's math, customer's tier attribution, archived tier editing, Change All rules, permissions. |  |
| 2026-11-06 | Matt Barge | v0.14: trimmed from 362 to 250 requirement ids with no decision changed. |  |
| 2026-11-06 | Matt Barge | v0.15: review must-fix items and the reports grill applied. |  |
| 2026-11-06 | Matt Barge | v0.16: final design review: grouped rule types, tier page, auto-fill, simulator, Audit Log, approved wording. |  |
| 2026-11-09 | Matt Barge | v0.17: Nov 9 follow-ups, review and seams fixes (277 ids), design system review (Set Rule, price indicator). |  |
| 2026-11-09 | Matt Barge | v0.17 trimmed for dev and QA: sections 2, 4, 5, 6, 8 and 9 cut; no requirement changed. | Detail in prd-merge-v29-map.md |
| 2026-11-09 | Matt Barge | v0.17: open work orders and Part Sales keep their tier; splitting reprices by the current tier; canned and range answers. | Detail in prd-merge-v29-map.md, section (o) |
| 2026-11-09 | Matt Barge | v0.17: Change Customer keeps the work order's tier; one Delete rule; fixed prices kept on split. | Detail in prd-merge-v29-map.md, section (q) |
| 2026-11-09 | Matt Barge | v0.17: no release-day gaps; change count and Audit Log entries per save; follower list names tiers only. | Detail in prd-merge-v29-map.md, section (r) |
| 2026-11-09 | Matt Barge | v0.17: receive window unchanged; auto-fill follows the last entered range; Alt+Down opens the range picker. | Detail in prd-merge-v29-map.md, section (s) |
| 2026-11-09 | Matt Barge | v0.17: Delete tooltip names estimates and Part Sales; split screen as today; Part Sale wording; canned price on receipt. | Detail in prd-merge-v29-map.md, section (t) |
| 2026-11-09 | Matt Barge | v0.17: the change count counts only what the user edited. | Detail in prd-merge-v29-map.md, section (t) |
| 2026-11-09 | Matt Barge | v0.17: removed the Sales by Customer line and mentions of features not planned. |  |
| 2026-11-09 | Matt Barge | v0.17: final design review tweaks: Set Rule starts on % Off, Work Order Matrix column, part source in price details, simpler Part Sale warning. | meetings/2026-11-09-final-design-review-outcomes.md |
| 2026-11-18 | Matt Barge | v0.17: Stefan's plan-review questions: a fixed line total's leftover cents can move a part's price by a cent on release day (S1-R3, S10-R13); a Manual price stays when the cost is changed to $0.00 (S11-R5, S11-R16); an archived tier on Same as previous tier keeps following its tier if that tier is archived later, and follows the deleted tier's tier if it is deleted (S10-E8); archived tiers have no Manage Customers (S9-R4). | Tiered Pricing Plan Review Q13–Q17, Matt's answers, Nov 18 |
| 2026-11-18 | Matt Barge | v0.17: consistency sweep, Matt's decisions: an archived tier on Same as previous tier keeps following the tier it followed when it was archived, with a new archived-grid notice (S10-E8, S4-R19); a part with no cost keeps a Fixed price, typed price or fixed line total (S10-N1, S12-N2); Default's Customers tab is view-only (S2-N8, S9-R4); new price details text when the customer is on a different tier (S12-R12, S12-R17); a fixed line total's split weighs cost × quantity and its leftover cent goes to the largest quantity-1 share (S10-R13); price details show only the rows that apply, and who typed a Manual price is in the audit log (S12-R2, S12-R4); the save toast counts like the edit bar (S4-R12); Add Range starts empty (S3-R16); receiving reprices from the cost the line was last priced from (S11-R9, S11-R10); canned inventory parts are priced as today (S11-R7); a save logs on every record it changed (S19-R23). | Consistency sweep (Claude and Codex), Matt's decisions, Nov 18 |
| 2026-11-18 | Matt Barge | v0.17: consistency sweep wording fixes, no change in behavior: S2-R5, S12-R20, S1-R3, Business Case, Goals, S2-R15, S10-R13, S17-R5, S2-R20, S19-R8, Terminology, Pricing source, Metadata, Epic row, S17-R2, Change Log 2026-11-05 notes. | Consistency sweep (Claude and Codex), Nov 18 |
| 2026-11-18 | Matt Barge | v0.17: price details show the matrix side in brackets after the matrix name, with no separate side or Cost Range row (S12-R2). | Matt, Nov 18 |
| 2026-11-19 | Matt Barge | v0.17: canvas question walk answers (Nov 19): S4-R28, S6-R6, S6 Error Handling, S7-R6, S7-R2, S15-R5, S5-R5, S4-R15, S2-R3, S3-R18, S8-N3, S6-R11, S3-R21, S3-R31, S2-R1, S2-R7, S2-R12, S5-N1, S19-E2, S3-R30, S3-R9, S3-R16, S4-R4, S4-R1, S4-R32, S6-R2, S6-R3, S7-R11, S8-R1, S8-R10, S8-R8, Story 8 Error Handling, S9-R23, S9-R17, S9-R18, S9-N6, S9-R3, S9-R7, S9-R8, S9-R9, S11-R2, S12-R5, S10-R13, S14-R2, section 8; report names "Sales By Tier" and "Sales By Category"; Design lines set to the final board ranges. | Matt's canvas walk, Nov 19 |
| 2026-11-17 | Matt Barge | v0.17: S18-R3 states what QuickBooks and AccountingHub each do today and that Tiered Pricing changes neither. | Stefan's plan review (Q7), Nov 17 |
| 2026-11-17 | Matt Barge | v0.17: engineering's plan review (Stefan): a matrix turns Active or Inactive when the category change is saved; the reports' credits rule; a categories-only save doesn't ask Change All; the archived-view notice is the second exception to no explanatory text; the work order Parts tab gets the Part Sale table's layout (S12-R20) and its Actions column works like Part Sale's (S12-R21). | Stefan's plan review, Nov 17 |
| 2026-11-16 | Matt Barge | v0.17: QA's questions (Bilal): breadcrumbs start at Pricing; Delete tier says "This can't be undone."; categories change only in Edit and price from Save; the first and last ranges can't be removed; rule-type changes count and are logged; the save message by kind of change; the Part Sale column reads "Same as work orders"; the shared-matrix line stays on the page; Create Category; Uncategorized's QuickBooks item can be changed; the Customers filter options are defined; a line added to a paid work order goes on a new work order at the current tier; Part Sale price details; columns keep their place. | Bilal's QA questions, Nov 16 |
| 2026-11-12 | Matt Barge | v0.17: the reports no longer have a Credits not tied to a part row, so that name is no longer reserved for tiers, categories or the Open API (S2-R3, S8-N3, S18-R4). | Sales By Tier and Category, Milan's reports question 14 |
| 2026-11-12 | Matt Barge | v0.17: engineering's tech plan answers, round 3: archived tiers in the archived view are in the order they were archived, earliest first (S4-R19). | Milan's tech plan comment, round 3 |
| 2026-11-11 | Matt Barge | v0.17: engineering's tech plan answers, round 2 continued: a cost edited to $0.00 sets the sell price to $0.00 (S10-N1); a matrix with no rules gets a copy of the General Matrix rules on release day (S1-R9). | Milan's tech plan comment, round 2 |
| 2026-11-11 | Matt Barge | v0.17: engineering's tech plan answers, round 2: received parts also reprice on a category change (S1-R3, S11-R9), the Open API refuses the reserved category name, Same as previous tier in the archived view follows the column to its left, hover names the previous tier and the tier that prices, both discard dialogs read Keep Editing / Discard Changes. | Milan's tech plan comment, round 2 |
| 2026-11-11 | Matt Barge | v0.17: engineering's tech plan answers: QuickBooks books by the line's category, received parts reprice on a category change, reserved category name, Fixed Rules sorting stays on SV-11258, 50-character tier names, the customer card shows the client's tax name, renamed tier names, notice hidden without See Financial Data, leftover cent as today, refused second save, matrix and Categories sorting, no part status in Priced by, grid messages, save toast, per-tab Edit, hover text, simulator in the archived view, typed part numbers, exact rounding. | Milan's tech plan comment, Nov 11 |
| 2026-11-10 | Matt Barge | v0.17: canvas audit, design system wording: Create Tier and Create Matrix, category Delete in the ⋯ menu, secondary Close in the archive-blocked dialog, sentence-case rule groups, dark bulk bar at the top of Manage Customers, Default badge only once renamed, reserved-name message, no source line without one, screen ranges. | reviews/2026-11-10-canvas-audit.md |
| 2026-11-09 | Matt Barge | v0.17: tech review fixes: release-day work orders keep Default, tier Delete rules, split reprices, Audit Log, paging. | Detail in prd-merge-v29-map.md, section (v) |
| 2026-11-09 | Matt Barge | v0.17: stories renumbered into build order (grid, simulator and Categories page moved up); every id renumbered. | Old-to-new table in prd-merge-v29-map.md, section (w) |
