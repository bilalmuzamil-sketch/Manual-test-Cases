# SV-14179 — Customer Portal organization profile + logo bound to the signed organization (18 Dec 2026)

Task, assignee Stefan, QA Assignee empty, no Powertools plan. Settings per QA lead: API mode, no recording, no technical section.
PR #5035 (merge 0a29ad6ebc) backend only: `GET /organizations/{id}` (profile) and `GET /organizations/{id}/logo` (header logo)
now resolve the organization from the signed `X-Organization-Id` header and refuse (401) a path naming another org.
Staging v26.50.3-4c1633a CONTAINS it; production v26.50.3-108db2b does not.

## How the portal uses the two routes (read from ShopView/shopview-portal @ HEAD, cf41d8c)
- Portal side sends `X-Organization-Id` = the path id on both calls (`app/Http/Integrations/ShopView/Requests/GetLogo.php`,
  `GetOrganization.php`) — so the portal half is there.
- **Logo:** fetched at every portal sign-in (`AuthService::syncClient` → `Client::syncBrandingWithCore` → `ClientLogoService::refresh`
  → GetLogo), and on organization/contact webhooks. Stored on the portal; skipped if unchanged; on failure it logs and keeps the old one.
- **Profile:** at sign-in the portal reads the organization from ShopView's database (`CoreOrganization::find`), NOT from the route.
  The changed profile route is used only by the portal admin command `client:sync-info` (`app/Console/Commands/SyncClientInfo.php`).
- **Login page** before sign-in has no organization (Tenant::current() null) → standard ShopView logo.

## Checks (live)
| # | Check | Result |
|---|---|---|
| 1 | Second organization made for the test: `POST /api/register` as staging admin → "ZZAUTOTEST SV-14179 Org B 298" (id 9b16aed7-b7d8-44ca-9f51-61e1d90b1a10), owner bilal.muzamil+sv14179@shopview.com confirmed from the invitation e-mail (password in /tmp only) | done |
| 2 | Org B: logo "ORG B SV-14179" (600×200) uploaded in ShopView (`organization-details/upload-logo` 201), then portal sign-in (app token → portal `sso-login` 200) | portal header shows `/logo/9b16aed7…`, 600×200; portal `/logo` bytes decode to the **identical pixels** as the upload → the portal fetched it through the changed logo route with its signed request |
| 3 | Org A (Foothills Group Inc, d55bc308): portal sign-in | header shows `/logo/d55bc308…` (Iron Ridge, 2172×724), as before |
| 4 | Production (before, no change): portal sign-in, Truck Hill org 72b2cc90 | header shows `/logo/72b2cc90…` (310×163) |
| 5 | Login page before sign-in | standard ShopView logo (no organization yet) on staging, same design as before |

## Not testable from any screen (covered by the developer's tests PortalOrganizationProfileAndLogoTest / SignedOrganizationResolverTest)
- The profile route itself: only the portal's admin command uses it.
- A path naming another organization → 401: the calls are server-to-server and signed by the portal; no user can send a mismatched pair.

Exhibit: ev/SV-14179_portal-logo.png (3 measured boxes, review crops viewed). Test data left: Org B (+ an earlier register
attempt "ZZAUTOTEST SV-14179 Org B …" with an example.com owner that was never confirmed), its logo.

## Posted (18 Dec 2026)
Comment **84030** (PASSED, 3 of 3), picture 66336. Pre-post: staging v26.50.3-4c1633a / prod v26.50.3-108db2b unchanged; ticket
had only Stefan's 83971. **Corrected in place at 07:36 (UTC-5):** the first version had a check 4 claiming the organization
name was unchanged — the name I had seen ("ZZ SV14179" / "Admin Shopview") is the signed-in USER, not the organization, so it
was unproven and was removed; the step labels were verified live (profile menu → "Customer Portal New"; Settings →
Organization tab, pencil on the logo) and corrected. The edit note first carried a guessed time (07:59); Jira recorded 07:35,
so the note was rewritten to the real minute (07:36) and read back.
Then label QAcomplete + QA Assignee Bilal + transition **5** (Task workflow; 9 is "TESTING STAGE" for Tasks) → Ready for Production.
Learning check: playbook §BO; lessons row.
