# SV-11171 production audit check - 23 Dec 2026 - STOPPED, NOT TESTED

QA lead, 23 Dec: "Stop, let chat GPT do it because earlier chat GPT did this ticket and it may have some context related to that."
**No switch was made on Production by this session, nothing was posted on Jira, no verdict.** `scripts/switch.mjs` was only started in its look-only mode, then stopped.

Read before stopping (code + Jira, not live-tested):
- Production build v26.52.0-7ce06cb contains both changes (PR #5098 85f8437f1e, PR #5108 4475853ceb).
- No ShopView screen or API shows the record; it is only in Engineering's audit database (`audit_log`).
- The record is written by `ImpersonateCommandHandler` with action `impersonation_started` (21 characters), operator, target user and target organization. The documented table (`infrastructure/services/audit-worker/worker.py` L9-26) has `action VARCHAR(10)`. If the Production table is still that narrow, the row may be refused. Stefan listed checking this width as a step before the release (SV-12943 comment 84253); no confirmation found in Jira or Slack.
- Refused switches write no audit row.
