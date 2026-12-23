# Ship To — RESUME
## NOW (23 Dec 2026 ~10:40 UTC)
- Prepared, nothing running. Waiting on W16 (start, which way, scope, PRD check, held tests, sign-in).
- When he starts: save his cookie as `/tmp/qa-cookies/sv13430-sso.txt` and `qb1-sso.txt` (`sv_sso_session=<value>`, chmod 600) → `build/ship-to/e2e/run.sh sv13430 signin tests/00-signin.spec.ts` (log /tmp/claude-0/st-signin.log) → `python3 build/ship-to/run70/fetch_run70.py` (cases may have changed) → group A, section 01.
- Saved sign-ins are dead (Staging 401 since 22 Dec 10:37 UTC; sv13430api and qb1 answer sso_required).
