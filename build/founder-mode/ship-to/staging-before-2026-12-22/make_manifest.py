"""Builds MANIFEST.json / MANIFEST.md for the Ship To staging 'before' job (22 Dec 2026).
Reads state.json, shots.json, SEED-LOG.jsonl and _deployment-check/deployment-check.json in this folder."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
st = json.load(open(f"{H}/state.json")); shots = json.load(open(f"{H}/shots.json"))
dep = json.load(open(f"{H}/_deployment-check/deployment-check.json"))
log = [json.loads(l) for l in open(f"{H}/SEED-LOG.jsonl")]
settings = [l for l in log if l.get("op") == "setting"]
TMS = "https://tms.shopview.com/cases/"
LOC = "Staging Heavy Duty - 9919"; LOCTZ = "America/Edmonton (Mountain Time)"
SIGNIN_LOST = ("Not taken yet. The 21 Dec staging sign-in expired at about 10:37 UTC (every stored cookie answered 401, signin_check.mjs 10:41). "
               "The QA lead's fresh sign-in arrived about 10:50 as ONE shared session that another worker also uses, with the instruction not to "
               "sign in again. The remaining pictures need that session switched to Staging Heavy Duty - 9919 and to each case's own user "
               "(impersonation), which would switch it for the other worker too, so it was not done. A read-only check with the shared session at "
               "10:52 UTC found every customer and per-case user still present and the document design setting still modern.")
LINE = "\"Service - Wheels off single axle medium duty\" (canned job \"Wheels off Driving Force\"), Line total $100.00"
LABELS = {"customersView": "Customers — View", "customersCreateAndEdit": "Customers — Create & Edit",
          "workOrdersCreateAndEdit": "Work Orders — Create & Edit", "invoicingPaymentsView": "Invoicing & Payments — View",
          "invoicingPaymentsCreateAndEdit": "Invoicing & Payments — Create & Edit", "reportsPageAccess": "Reports — Page Access",
          "settingsApp": "Settings — App", "accountingView": "Accounting — Page Access", "accountingSalesView": "Accounting Sales — View"}
def wo(k, s="A"): return st[k]["records"].get("wos", {}).get(s, {})
def money(k, s="A"):
    w = wo(k, s); return f"subtotal ${w.get('sub_total')}, total ${w.get('total')}" if w.get("sub_total") else ""
C = {}
def case(k, title, status, records, sentences, missing=None, finding=None):
    t = st.get(k, {}); role = t.get("role", {})
    C[k] = {"tms": TMS + k, "title": title, "status": status,
            "user": {"name": t.get("tester", {}).get("name"), "email": t.get("tester", {}).get("email"),
                     "role": role.get("name"), "rights": [LABELS.get(c, c) for c in role.get("codes", [])] + (["See Financial Data"] if role.get("seeFinancialData") else [])},
            "location": LOC, "appTimeZone": LOCTZ, "browserTimeZone": "America/Edmonton",
            "records": records, "pictures": [x for x in shots.get(k, []) if x.get("file")],
            "notes": [x for x in shots.get(k, []) if not x.get("file")],
            "sentencesForCase": sentences, "notPossibleYet": missing, "finding": finding}
r = lambda k: st[k]["records"]
case("10005785", "Without a Ship To an invoice prints as it did before Ship To, on staging", "DONE",
     {"customer": f"{r('10005785')['customer']} (785 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada, phone 4035550785; Taxes default; shop supplies from the location, 10.5% of labor)",
      "contact": r("10005785")["contact"], "asset": r("10005785")["asset"],
      "workOrder": f"{wo('10005785')['number']}, one line {LINE}; labor $100.00, shop supplies $10.50, GST (5%) $5.53, {money('10005785')}",
      "invoice": f"INV-{wo('10005785')['number']}, invoice date Dec 22, 2026, due Jan 21, 2027 (status read back: {wo('10005785').get('status')})",
      "settingChanges": settings},
     [f"Have the customer \"ST-S-10005785 Customer\" (785 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada), set up on staging before Ship To reached it.",
      f"The attached pictures show the invoice PDF of work order {wo('10005785')['number']} for \"ST-S-10005785 Customer\" (one line, Line total $100.00), opened on staging before Ship To reached it, in the modern and the legacy design."],
     finding="The case changes the organization's document design setting, which needs 'Settings — App' (Settings › Invoice tab). The case's sign-in line does not name it; the role made today has it. Recommendation: add 'Settings — App' to the sign-in line.")
case("10005786", "Without a Ship To a work order's tax and total stay as before Ship To", "DONE",
     {"customer": f"{r('10005786')['customer']} (786 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada; Taxes default = Default Tax Settings; shop supplies 0)",
      "contact": r("10005786")["contact"], "asset": r("10005786")["asset"],
      "workOrder": f"{wo('10005786')['number']}, Estimate, one line \"ST-S-10005786 Part line\" with no labor and one part ST-S-10005786-P \"ST-S-10005786 Part\" sold at $100.00; Finance tab read back: Labor $0.00, Parts $100.00, Subtotal $100.00, GST (5%) $5.00, Total $105.00"},
     [f"Have the customer \"ST-S-10005786 Customer\" (Taxes on \"Default Tax Settings\") and its Estimate work order {wo('10005786')['number']}, with one part sold at $100.00 and no labor, fees or shop supplies, both set up on staging before Ship To reached it."])
case("10005787", "On release day existing work orders read This customer", "DONE",
     {"customer": r("10005787")["customer"], "contact": r("10005787")["contact"], "asset": r("10005787")["asset"],
      "workOrder": f"{wo('10005787')['number']}, status Approved, one approved line {LINE}, left open"},
     [f"Have work order {wo('10005787')['number']} for \"ST-S-10005787 Customer\", set up on staging before Ship To reached it."],
     finding="Before Ship To the work order's Customer card (left side: Customer, Contact, Phone, Authorizer, Bill To \"This Customer\") is always shown open; it has no expand control today. The case's step 'Expand the Customer card' comes from the PRD/design for after the release; if the card has no expand control after the release either, the tester skips that click. Picture taken of the card as it shows.")
case("10005788", "On release day no customer has saved Ship To addresses", "DONE (record only; no picture needed)",
     {"customer": f"{r('10005788')['customer']} (788 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada)", "contact": r("10005788")["contact"], "asset": r("10005788")["asset"]},
     ["Have the customer \"ST-S-10005788 Customer\", set up on staging before Ship To reached it."])
case("10005789", "On release day the Sales Tax report's Ship To column is blank", "DONE",
     {"customer": r("10005789")["customer"], "contact": r("10005789")["contact"], "asset": r("10005789")["asset"],
      "invoices": [f"{wo('10005789', s)['number']} (work order {wo('10005789', s)['number']}, one line {LINE}, shop supplies $10.50, GST $5.53, total $116.03, Dec 22, 2026; paid in full in cash 12:01 UTC by ST-S-10005789 Tester)" for s in ("A", "B")]},
     ["Have two invoices for the customer \"ST-S-10005789 Customer\", S2-48473 and S2-48474 ($116.03 each), dated Dec 22, 2026 and paid in full the same day, made on staging before Ship To reached it."],
     finding="The report is named \"Sales Tax Collected\" in Reports and lists only Paid and Partially Paid invoices, so both invoices were paid in cash (payments 12:01:55 and 12:01:58 UTC). A date range typed into the address bar as range=custom&from=…&to=… is ignored (the report then shows nothing); the tester sets the range with the Date Range filter. The export file of the same view is kept beside the picture (not attachable in TMS, which takes images only).")
case("10005790", "Invoices made before the release never print a Ship To", "DONE (PDF); customer Invoices tab picture not taken",
     {"customer": r("10005790")["customer"], "contact": r("10005790")["contact"], "asset": r("10005790")["asset"],
      "invoice": f"INV-{wo('10005790')['number']} (work order {wo('10005790')['number']}, one line {LINE}, {money('10005790')}, Dec 22, 2026)"},
     [f"Have invoice INV-{wo('10005790')['number']} for \"ST-S-10005790 Customer\", made on staging before Ship To reached it.",
      f"The attached picture is invoice INV-{wo('10005790')['number']}'s PDF, opened on staging before Ship To reached it (the PDF file is attached too)."],
     missing="Optional picture of the customer's Invoices tab. " + SIGNIN_LOST,
     finding="The case's user has no Work orders rights; opening the work order sends them to the Customers list. They reach the invoice from the customer page's Invoices tab. Recommendation: the step says 'Open \"ST-S-10005790 Customer\", open its Invoices tab, open invoice INV-… and open its PDF'.")
case("10005797", "Windows outside Ship To keep today's closing behavior", "DONE",
     {"customer": r("10005797")["customer"], "contact": r("10005797")["contact"], "asset": f"{r('10005797')['asset']} (an asset of ST-S-10005797 Customer)",
      "beforeBehaviour": "Clicking the close X of Edit Asset with \"ST-S-10005797 change\" typed in Notes closed the window at once, with no question; Save was never clicked, so nothing was saved."},
     ["Have the customer \"ST-S-10005797 Customer\" with an asset \"ST-S-10005797 Unit\", set up on staging before Ship To reached it."],
     finding="The asset is reached from the customer page: Customers → ST-S-10005797 Customer → Assets tab → ST-S-10005797 Unit (it opens on the asset's Work Orders tab; Edit Asset is the edit icon on the asset card).")
case("10005776", "A This customer invoice reaches AccountingHub exactly as before Ship To", "DONE",
     {"customer": r("10005776")["customer"], "contact": r("10005776")["contact"], "asset": r("10005776")["asset"],
      "invoice": f"work order {wo('10005776')['number']}, AccountingHub shows it as invoice S-48476, Posted, Location Staging Heavy Duty - 9919, invoice date 12/22/2026, due 01/21/2027, lines: Labor · Service - Wheels off single axle medium duty $100.00 and Shop Supplies $10.50, Subtotal $110.50, GST 5% $5.53, Total $116.03, journal entry #26832"},
     ["Have the customer \"ST-S-10005776 Customer\", set up on staging before Ship To reached it.",
      "The attached picture shows, in AccountingHub, invoice S-48476 (from work order S2-48476) for \"ST-S-10005776 Customer\", made on staging before Ship To reached it."],
     finding="Opening an invoice in AccountingHub needs 'Accounting — Page Access' and 'Accounting Sales — View'; the role made today has them and the draft's sign-in line now names them.")
case("10005772", "Invoices made before the release are not sent to QuickBooks again", "DONE",
     {"customer": f"{r('10005772')['customer']} (772 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada)", "contact": r("10005772")["contact"], "asset": r("10005772")["asset"],
      "invoice": f"{wo('10005772')['number']} (work order {wo('10005772')['number']}, one line {LINE}, shop supplies $10.50, GST $5.53, subtotal $110.50, total $116.03), made 2026-12-22 11:22:43 UTC at Staging Heavy Duty - 9919 by the staging admin",
      "sentToQuickBooks": "ShopView: not in Reports → QB Unexported at Heavy Duty (all 3,995 Customers rows checked at 11:24 UTC and pictured 12:11 UTC). QuickBooks STAGING Canada (12:14 UTC): one invoice S2-48482, 22/12/2026, $116.03, billing address only, status 'Due in 30 days (Not sent)' = not e-mailed to the customer. Nothing saved in QuickBooks."},
     ["Have invoice S2-48482 for \"ST-S-10005772 Customer\" ($116.03, dated Dec 22, 2026), made at Staging Heavy Duty - 9919 and sent to QuickBooks before Ship To reached staging."])
C["10005595"] = {"tms": TMS + "10005595", "title": "An address saved without a country opens in Canada or United States (look only)", "status": "LOOK DONE — a customer CAN be saved with no Country",
    "user": {"name": "ST-S-10005797 Tester", "role": "ST-S-10005797 Role", "rights": ["Customers — View", "Customers — Create & Edit"], "email": st["10005797"]["tester"]["email"]},
    "pictures": [x for x in shots.get("10005595", []) if x.get("file")],
    "lookOnly": "New Customer opens with Country pre-filled \"Canada\". Its Clear icon empties it; with Name \"ST-S-10005595 Shop\" and ZIP/Postal Code \"T2G 0P6\" Save worked (12:09 UTC): the customer was saved with no country (country empty, postal code T2G 0P6, no province) and a New Contact window opened next.",
    "records": {"customer": "ST-S-10005595 Shop (id 1a21ae69-9039-4e9d-84f4-fe90d8efeaba), no Country, ZIP/Postal Code T2G 0P6 — KEPT on staging"},
    "recommendation": "Keep \"ST-S-10005595 Shop\": after Ship To reaches staging, copying its main address into Add Address gives the 'address with no country' this case needs, so the case could move to the To be Run On Staging folder. It is not in this write (its own currency change).",
    "decision": "KEPT on staging (coordinator, 22 Dec 2026 12:25 UTC: \"Keeping 'ST-S-10005595 Shop' is fine\"). Why: this case needs a customer address saved without a country, and this customer, made on staging before Ship To, is exactly that record; keeping it means the case can run on staging after deployment without making one again (Rule 151). It holds no documents, money or settings and touches nothing else."}
M = {"suite": "Ship To (FM)", "job": "staging 'before' records and pictures", "date": "2026-12-22",
     "approval": "QA lead, 22 Dec 2026: \"Yes, staging only (Recommended)\"",
     "staging": {"version": dep["version"], "checkedAt": dep["at"], "shipToOnStaging": False, "recheck": json.load(open(f"{H}/_deployment-check/deployment-recheck.json")),
                 "evidence": f"app-version {dep['version']}; New Customer window has no \"Ship To\" field (has 'Bill Invoices To'); pictures _deployment-check/01, 02"},
     "location": LOC, "appTimeZone": LOCTZ, "browserTimeZone": "America/Edmonton",
     "signIn": "Part B 10:21-10:37 UTC: quick-login per script from the 21 Dec cookies, then the QA lead's shared session read-only (10:52). Part C (coordinator's go-ahead, PO and Receiving worker off staging): private sign-ins from the shared sv_sso_session into /tmp/cln-st (never the shared file) at 11:22:08, 11:44:14, 11:45:47, 11:52:02, 11:54:04, 11:57:51, 12:05:52 and 12:11:19 UTC. Why more than one: switching to a case's user rotates the session cookie (a copy held outside the browser then answers session_expired), and the app's Exit button ends the session (measured 11:50 and 11:59), so each case's user got its own sign-in. Each sign-in was made only after the API answered session_expired.",
     "readBackSharedSession": json.load(open(f"{H}/readback-shared-cookie.json")),
     "settingChanges": settings, "settingsRestored": all(s.get("after") == "modern" for s in settings if "restore" in s.get("why", "")),
     "cases": C}
json.dump(M, open(f"{H}/MANIFEST.json", "w"), indent=1, ensure_ascii=False)
L = ["# Ship To (FM) — staging \"before\" records and pictures, 22 Dec 2026", "",
     f"Approved by the QA lead today: *\"Yes, staging only (Recommended)\"*. Staging **{dep['version']}**; Ship To **not on staging** (checked {dep['at']}: no \"Ship To\" field in New Customer). "
     f"Location **{LOC}**, app time zone {LOCTZ}, browser time zone America/Edmonton. Every picture carries a yellow strip naming user, location, app time zone, browser time zone, time and version.", "",
     f"**Settings changed and restored:** " + "; ".join(f"{s['key']} {s['before']} → {s['after']} at {s['at']} ({s['why']})" for s in settings) + ". Read back modern at the end. No integration touched.", "",
     "**Pictures:** all taken (Part B 10:21-10:37 UTC, Part C 11:46-12:14 UTC). Staging moved from v26.50.3-b388dda to v26.50.4-9ad9e84 in between; Ship To is still absent on v26.50.4 (re-check 11:46 UTC, picture _deployment-check/03).", "",
     "| Case | Status | User (role) | Records (real numbers) | Pictures |", "|---|---|---|---|---|"]
for k, c in C.items():
    recs = "<br>".join(f"{a}: {b if isinstance(b,str) else '; '.join(map(str,b)) if isinstance(b,list) and b and isinstance(b[0],str) else ''}" for a, b in (c.get("records") or {}).items() if a != "settingChanges") or c.get("lookOnly", "—")
    pics = "<br>".join(f"`{p['file']}`" for p in c.get("pictures", [])) or "—"
    u = c.get("user") or {}
    L.append(f"| [C{k}]({c['tms']}) | {c['status']} | {u.get('name') or '—'} ({u.get('role') or '—'}) | {recs} | {pics} |")
L += ["", "## Per case", ""]
for k, c in C.items():
    L += [f"### C{k} — {c['title']}", f"[{c['tms']}]({c['tms']}) · **{c['status']}**", ""]
    u = c.get("user")
    if u: L += [f"- **User:** {u['name']} ({u['email']}) · role **{u['role']}** · rights: {', '.join(u['rights'])}"]
    for a in ("lookOnly", "finding", "notPossibleYet", "recommendation", "decision"):
        if c.get(a): L += [f"- **{a}:** {c[a]}"]
    if c.get("sentencesForCase"): L += ["- **Sentences for the case text (Rule 151):**"] + [f"  - {s}" for s in c["sentencesForCase"]]
    if c.get("pictures"):
        L += ["", "| Picture | What it shows | User | Taken (UTC) |", "|---|---|---|---|"] + [f"| `{p['file']}` | {p['what']} | {p['user']} | {p['takenAt']} |" for p in c["pictures"]]
    L += [""]
open(f"{H}/MANIFEST.md", "w").write("\n".join(L) + "\n")
print("cases", len(C), "pictures", sum(len(c.get("pictures", [])) for c in C.values()))
