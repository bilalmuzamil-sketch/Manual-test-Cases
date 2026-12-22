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
case("10005786", "Without a Ship To a work order's tax and total stay as before Ship To", "RECORDS DONE — PICTURE NOT TAKEN",
     {"customer": f"{r('10005786')['customer']} (786 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada; Taxes default = Default Tax Settings; shop supplies 0)",
      "contact": r("10005786")["contact"], "asset": r("10005786")["asset"],
      "workOrder": f"{wo('10005786')['number']}, status read back Estimate, one line \"ST-S-10005786 Part line\" with no labor (fixed price $0.00) and one part ST-S-10005786-P \"ST-S-10005786 Part\", quantity 1, sell $100.00 (cost $60.00); no fees or shop supplies; read back: subtotal $100.00, GST (5%) $5.00, total $105.00; left open"},
     [f"Have the customer \"ST-S-10005786 Customer\" (Taxes on \"Default Tax Settings\") and its Estimate work order {wo('10005786')['number']}, with one part sold at $100.00 and no labor, fees or shop supplies, both set up on staging before Ship To reached it."],
     missing="Finance tab picture. " + SIGNIN_LOST)
case("10005787", "On release day existing work orders read This customer", "RECORDS DONE — PICTURE NOT TAKEN",
     {"customer": r("10005787")["customer"], "contact": r("10005787")["contact"], "asset": r("10005787")["asset"],
      "workOrder": f"{wo('10005787')['number']}, one approved line {LINE}, left open"},
     [f"Have work order {wo('10005787')['number']} for \"ST-S-10005787 Customer\", set up on staging before Ship To reached it."],
     missing="Customer card picture. " + SIGNIN_LOST)
case("10005788", "On release day no customer has saved Ship To addresses", "DONE (record only; no picture needed)",
     {"customer": f"{r('10005788')['customer']} (788 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada)", "contact": r("10005788")["contact"], "asset": r("10005788")["asset"]},
     ["Have the customer \"ST-S-10005788 Customer\", set up on staging before Ship To reached it."])
case("10005789", "On release day the Sales Tax report's Ship To column is blank", "RECORDS DONE — PICTURE AND EXPORT NOT TAKEN",
     {"customer": r("10005789")["customer"], "contact": r("10005789")["contact"], "asset": r("10005789")["asset"],
      "invoices": [f"INV-{wo('10005789', s)['number']} (work order {wo('10005789', s)['number']}, one line {LINE}, GST $5.53, {money('10005789', s)}, Dec 22, 2026)" for s in ("A", "B")]},
     [f"Have two invoices for the customer \"ST-S-10005789 Customer\" (INV-{wo('10005789','A')['number']} and INV-{wo('10005789','B')['number']}, both dated Dec 22, 2026), made on staging before Ship To reached it."],
     missing="Sales Tax report picture (date range 12/01/2026 to 12/22/2026, search \"ST-S-10005789\") and the export file. " + SIGNIN_LOST)
case("10005790", "Invoices made before the release never print a Ship To", "DONE (PDF); customer Invoices tab picture not taken",
     {"customer": r("10005790")["customer"], "contact": r("10005790")["contact"], "asset": r("10005790")["asset"],
      "invoice": f"INV-{wo('10005790')['number']} (work order {wo('10005790')['number']}, one line {LINE}, {money('10005790')}, Dec 22, 2026)"},
     [f"Have invoice INV-{wo('10005790')['number']} for \"ST-S-10005790 Customer\", made on staging before Ship To reached it.",
      f"The attached picture is invoice INV-{wo('10005790')['number']}'s PDF, opened on staging before Ship To reached it (the PDF file is attached too)."],
     missing="Optional picture of the customer's Invoices tab. " + SIGNIN_LOST,
     finding="The case's user has no Work orders rights; opening the work order sends them to the Customers list. They reach the invoice from the customer page's Invoices tab. Recommendation: the step says 'Open \"ST-S-10005790 Customer\", open its Invoices tab, open invoice INV-… and open its PDF'.")
case("10005797", "Windows outside Ship To keep today's closing behavior", "RECORDS DONE — PICTURE NOT TAKEN",
     {"customer": r("10005797")["customer"], "contact": r("10005797")["contact"], "asset": f"{r('10005797')['asset']} (an asset of ST-S-10005797 Customer)"},
     ["Have the customer \"ST-S-10005797 Customer\" with an asset \"ST-S-10005797 Unit\", set up on staging before Ship To reached it."],
     missing="Edit Asset close picture and screen recording. " + SIGNIN_LOST)
case("10005776", "A This customer invoice reaches AccountingHub exactly as before Ship To", "RECORDS DONE — PICTURE NOT TAKEN",
     {"customer": r("10005776")["customer"], "contact": r("10005776")["contact"], "asset": r("10005776")["asset"],
      "invoice": f"INV-{wo('10005776')['number']} (work order {wo('10005776')['number']}, one line {LINE}, {money('10005776')}, Dec 22, 2026); AccountingHub is on for staging (organization setting read back: accountingHubEnabled true)"},
     ["Have the customer \"ST-S-10005776 Customer\", set up on staging before Ship To reached it.",
      f"The attached picture shows, in AccountingHub, invoice INV-{wo('10005776')['number']} for \"ST-S-10005776 Customer\" (one line, Line total $100.00), made on staging before Ship To reached it."],
     missing="AccountingHub invoice picture. " + SIGNIN_LOST,
     finding="Opening an invoice in AccountingHub needs 'Accounting — Page Access' and 'Accounting Sales — View'; the case's sign-in line does not name them. The role made today has them. Recommendation: add both to the sign-in line.")
C["10005772"] = {"tms": TMS + "10005772", "title": "Invoices made before the release are not sent to QuickBooks again", "status": "LOOK ONLY",
    "lookOnly": "Not re-measured (sign-in lost). Today's PO and Receiving staging job read at 10:08 UTC that Staging Heavy Duty - 9919 and QB Location (both Canada) are connected to QuickBooks, plus Las Goku (US). Playbook §T (9 Dec, proven): Heavy Duty's invoices land in the sandbox company \"STAGING Canada\" (sandbox.qbo.intuit.com), which only the QA lead's Intuit login opens. No integration was touched and no invoice was made for this case.",
    "notPossibleYet": "A picture of the invoice in QuickBooks needs the QA lead's Intuit session. Note: every invoice made at Heavy Duty today (S2-48471, S2-48473 to S2-48476) is exported to QuickBooks by the app on its own.",
    "recommendation": "Make invoice for \"ST-S-10005772 Customer\" at Staging Heavy Duty - 9919 (it goes to STAGING Canada) and picture it in QuickBooks with the QA lead's Intuit session, once he agrees."}
C["10005595"] = {"tms": TMS + "10005595", "title": "(look only) New Customer without Country", "status": "LOOK ONLY — NOT DONE",
    "lookOnly": "New Customer on staging (10:21 UTC, admin) opens with Country pre-filled \"Canada\" (deployment check picture 02). Whether Country can be cleared and the customer saved with a Canadian postal code was not tried before the sign-in was lost.",
    "notPossibleYet": SIGNIN_LOST}
M = {"suite": "Ship To (FM)", "job": "staging 'before' records and pictures", "date": "2026-12-22",
     "approval": "QA lead, 22 Dec 2026: \"Yes, staging only (Recommended)\"",
     "staging": {"version": dep["version"], "checkedAt": dep["at"], "shipToOnStaging": False,
                 "evidence": f"app-version {dep['version']}; New Customer window has no \"Ship To\" field (has 'Bill Invoices To'); pictures _deployment-check/01, 02"},
     "location": LOC, "appTimeZone": LOCTZ, "browserTimeZone": "America/Edmonton",
     "signIn": "10:21-10:37 UTC: API through staging-admin.mjs quick-login (one per script run, from the 21 Dec cookies); browser through qa-branch-boot.mjs bootOrigin and impersonation of each case's user. After 10:50: the QA lead's fresh shared session, used read-only (readback-shared-cookie.json). " + SIGNIN_LOST,
     "readBackSharedSession": json.load(open(f"{H}/readback-shared-cookie.json")),
     "settingChanges": settings, "settingsRestored": all(s.get("after") == "modern" for s in settings if "restore" in s.get("why", "")),
     "cases": C}
json.dump(M, open(f"{H}/MANIFEST.json", "w"), indent=1, ensure_ascii=False)
L = ["# Ship To (FM) — staging \"before\" records and pictures, 22 Dec 2026", "",
     f"Approved by the QA lead today: *\"Yes, staging only (Recommended)\"*. Staging **{dep['version']}**; Ship To **not on staging** (checked {dep['at']}: no \"Ship To\" field in New Customer). "
     f"Location **{LOC}**, app time zone {LOCTZ}, browser time zone America/Edmonton. Every picture carries a yellow strip naming user, location, app time zone, browser time zone, time and version.", "",
     f"**Settings changed and restored:** " + "; ".join(f"{s['key']} {s['before']} → {s['after']} at {s['at']} ({s['why']})" for s in settings) + ". Read back modern at the end. No integration touched.", "",
     f"**⚠ Pictures still to take:** {SIGNIN_LOST}", "",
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
    for a in ("lookOnly", "finding", "notPossibleYet", "recommendation"):
        if c.get(a): L += [f"- **{a}:** {c[a]}"]
    if c.get("sentencesForCase"): L += ["- **Sentences for the case text (Rule 151):**"] + [f"  - {s}" for s in c["sentencesForCase"]]
    if c.get("pictures"):
        L += ["", "| Picture | What it shows | User | Taken (UTC) |", "|---|---|---|---|"] + [f"| `{p['file']}` | {p['what']} | {p['user']} | {p['takenAt']} |" for p in c["pictures"]]
    L += [""]
open(f"{H}/MANIFEST.md", "w").write("\n".join(L) + "\n")
print("cases", len(C), "pictures", sum(len(c.get("pictures", [])) for c in C.values()))
