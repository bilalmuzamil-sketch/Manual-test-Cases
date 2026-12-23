"""Ship To: drafts from tech plan revision 11 (Phase 11, 23 Dec 2026), checked against PRD v36. Local files only, no TMS write."""
import json, os, html as H
HERE = os.path.dirname(os.path.abspath(__file__))
AUTO = "AUTOMATION: Not available on Build to test Yet - Not yet checked against a build"
e = lambda s: H.escape(s, quote=False).replace("'", "&#039;").replace('"', "&#34;")
ul = lambda i: "<ul>" + "".join(f"<li>{e(x)}</li>" for x in i) + "</ul>"
ol = lambda i: "<ol>" + "".join(f"<li>{e(x)}</li>" for x in i) + "</ol>"
def exp(rs):
    return "".join(f"<p><strong>Step {n}:</strong></p>" + ul([r] if isinstance(r, str) else r) for n, r in enumerate(rs, 1)) + f"<p></p><p>{e(AUTO)}</p>"
LIVE = {c["id"]: c for c in json.load(open(HERE + "/tms-live-2026-12-23.json"))["cases"]}
D = {}
def new(k, title, refs, section_id, pre_l, sr, why, source):
    assert len(title) <= 80, k
    D[k] = dict(kind="NEW", title=title, refs=refs, section_id=section_id, why=why, source=source,
                preconditions=ul(pre_l), steps=ol([s for s, _ in sr]), expected=exp([r for _, r in sr]))
sec = lambda cid: LIVE[cid]["section_id"]
SIGN = "Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'"
PRD = "PRD v36 (Confluence 1044676610, 22 Dec 2026) "
def opencust(n):
    return [(f'Open the customer page of "{n} Shop" (Customers in the top menu, then click the name; type it in Search if it is not listed).', "The customer page opens."),
            ('Click the edit icon at the top right of the customer card.', "The Edit Customer window opens."),
            ('Click the "Ship To" field.', "The Ship To list opens.")]
OPENWO = lambda w: f"Open work order {w} (type its number in the search box at the top of the page and click its row in the results)."
CARD = "Look at the Customer card at the left of the page (on a computer it is already open)."

# --- one existing case: a precondition is added, nothing else
c = LIVE[10007815]
old = "with an Estimate work order whose Ship To is a one-off address at 2313 Water Street, Kelowna, British Columbia V1Y 9S2 with Taxes &#34;ST-TP-13 HST&#34;.</li>"
assert c["preconditions"].count(old) == 1
add = old + e_li if (e_li := "<li>" + e('For the same customer "ST-TP-13 Other", have a second Estimate work order created for this test whose Ship To is a one-off address on another street with the same postal code: 2413 Water Street, Kelowna, British Columbia V1Y 9S2, with Taxes "ST-TP-13 HST".') + "</li>") else None
import re
D["10007815"] = dict(kind="CHANGE", id=10007815, title=c["title"], refs="SV-13630 (S4-R2 S4-R1 S4-R3)", section_id=c["section_id"],
    preconditions=c["preconditions"].replace(old, add), steps=c["steps"],
    expected=re.sub(r"<p>Last checked against build.*$", f"<p>{e(AUTO)}</p>", c["expected"], flags=re.S),
    why="The PRD gives this gray line only for a document on ANOTHER street with the same postal code. The test had only a document on the same street, so with the new build the line may not show and the test would fail wrongly.",
    source=PRD + "S4-R2, S4-R3; tech plan revision 11 D46")

new("TP11-1", "No Used before hint when the pre-selected tax was used on two streets", "SV-13630 (S4-R3 S4-R2)", sec(10005601),
    [SIGN + ".", 'Have a tax created for this test, "ST-TP11-1 HST" at 12%.',
     'Have a customer created for this test, "ST-TP11-1 Owner", with two Estimate work orders created for this test, both with Taxes "ST-TP11-1 HST" on their Ship To: one with the one-off address 611 Quarry Lane, and one with the one-off address 621 Quarry Lane, both in Kelowna, British Columbia V1Y 7B1.',
     'Have another customer created for this test, "ST-TP11-1 Shop", in Canada.'],
    opencust("ST-TP11-1") + [('Click "Add Address".', 'The "Add Address" window opens.'),
     ('Type "ST-TP11-1 Yard" in Name.', 'Name shows "ST-TP11-1 Yard".'), ('Type "611 Quarry Lane" in Address 1.', 'Address 1 shows "611 Quarry Lane".'),
     ('Type "Kelowna" in City.', 'City shows "Kelowna".'), ('Pick "British Columbia" in State/Province.', 'State/Province shows "British Columbia".'),
     ('Type "V1Y 7B1" in ZIP/Postal Code.', ['Taxes reads "ST-TP11-1 HST (12%)", pre-selected.', 'No "Used before in V1Y 7B1" line shows under Taxes, although the other street used that tax too.'])],
    "The plan moves this check to a new place in the app. Today's test has no document on another street, so it passes even if the check is broken.", PRD + "S4-R3; tech plan D46")

new("TP11-2", "A tax that comes with a picked suggestion is not replaced by an earlier tax", "SV-13632 (S6-R9), SV-13630 (S4-R2)", sec(10005645),
    [SIGN + ".", 'Have two taxes created for this test: "ST-TP11-2 HST" at 12% and "ST-TP11-2 PST" at 7%.',
     'Have a customer created for this test, "ST-TP11-2 Harbor", in Canada, with a saved Ship To address "ST-TP11-2 Harbor Yard" at 622 Quarry Lane, Kelowna, British Columbia V1Y 7B3 with Taxes "ST-TP11-2 HST".',
     'Have a customer created for this test, "ST-TP11-2 Owner", with two Estimate work orders created for this test: one whose one-off Ship To is 612 Quarry Lane, Kelowna, British Columbia V1Y 7B2 with Taxes "ST-TP11-2 HST", and one whose one-off Ship To is 622 Quarry Lane, Kelowna, British Columbia V1Y 7B3 with Taxes "ST-TP11-2 PST".',
     'Have another customer created for this test, "ST-TP11-2 Shop", in Canada.'],
    opencust("ST-TP11-2") + [('Click "Add Address".', 'The "Add Address" window opens.'),
     ('Type "612 Quarry Lane" in Address 1.', 'Address 1 shows "612 Quarry Lane".'), ('Type "Kelowna" in City.', 'City shows "Kelowna".'),
     ('Pick "British Columbia" in State/Province.', 'State/Province shows "British Columbia".'),
     ('Type "V1Y 7B2" in ZIP/Postal Code.', 'Taxes reads "ST-TP11-2 HST (12%)", pre-selected.'),
     ('Type "ST-TP11-2 Harbor" in Name.', 'Suggestions show under Name, headed "From other customers".'),
     ('Click the suggestion "ST-TP11-2 Harbor · ST-TP11-2 Harbor Yard".', ['Address 1 reads "622 Quarry Lane" and ZIP/Postal Code reads "V1Y 7B3".', 'Taxes reads "ST-TP11-2 HST (12%)", the tax saved on the picked address.']),
     ('Wait about 5 seconds.', 'Taxes still reads "ST-TP11-2 HST (12%)". It does not change to "ST-TP11-2 PST (7%)".')],
    "The developer lists this as a known gap he left open: the app can replace the copied tax. The customer would be charged the wrong tax.", PRD + "S6-R9, S4-R2; tech plan open follow-up SR-7")

S10 = sec(10007847)
def edit(n, street):
    return opencust(n) + [(f'Click the edit icon of "{n} Yard".', "The Edit Address window opens."), (f'Change Address 1 to "{street}".', f'Address 1 reads "{street}".')]
new("TP11-3", "A document you can't edit is in the first 10 even when it was made last", "SV-13636 (S10-R9 S10-N1)", S10,
    [SIGN + ", with access to the test location only.", "Have a second location in the organization that this user cannot access; below it is called the other location.",
     'Have a customer created for this test, "ST-TP11-3 Shop", with a saved Ship To address "ST-TP11-3 Yard" at 613 Richter Street, Kelowna, British Columbia V1Y 3V2, Canada.',
     'Have 12 Estimate work orders for "ST-TP11-3 Shop" created for this test, each with Ship To "ST-TP11-3 Yard": the first 11 at the test location, then work order ST-TP11-3-12, made last, at the other location (created by a user who can reach it).'],
    edit("ST-TP11-3", "623 Richter Street") + [('Click "Save" in the Edit Address window.',
     ['The question reads "12 open estimates use ST-TP11-3 Yard. Update them too?"', 'Work order ST-TP11-3-12 is the first in the list, with "(you can\'t edit it, so it keeps the old address)".', 'Nine of the other work orders follow it, then a blue "Show all" link.']),
     ('Click "Show all".', "All 12 work orders are listed, once each. Work order ST-TP11-3-12 is still the first.")],
    "Today's test for this uses three documents, so it never proves the note stays in view when the list is cut at 10.", PRD + "S10-R9; tech plan D44")
new("TP11-4", "The update question starts with 10 documents again each time it opens", "SV-13636 (S10-R9)", S10,
    [SIGN + ".", 'Have a customer created for this test, "ST-TP11-4 Shop", with a saved Ship To address "ST-TP11-4 Yard" at 614 Richter Street, Kelowna, British Columbia V1Y 3V3, Canada.',
     'Have 11 Estimate work orders for "ST-TP11-4 Shop" created for this test, each with Ship To "ST-TP11-4 Yard".'],
    edit("ST-TP11-4", "624 Richter Street") + [('Click "Save" in the Edit Address window.', ['The question reads "11 open estimates use ST-TP11-4 Yard. Update them too?"', 'Ten work orders are listed, then a blue "Show all" link.']),
     ('Click "Show all".', "All 11 work orders are listed."), ("Click the close X of the Edit Address window (if the app asks to discard changes, confirm).", "The Edit Address window closes."),
     ('Click the "Ship To" field.', "The Ship To list opens."), ('Click the edit icon of "ST-TP11-4 Yard".', 'The Edit Address window opens with Address 1 "614 Richter Street".'),
     ('Change Address 1 to "624 Richter Street".', 'Address 1 reads "624 Richter Street".'),
     ('Click "Save" in the Edit Address window.', 'Ten work orders are listed again, then the blue "Show all" link.')],
    "The plan says the list starts short again each time the question opens. Also proves the smallest case, 11 documents.", PRD + "S10-R9; tech plan D44")

new("TP11-5", "In history an older version shows a Ship To at another place, read-only", "SV-13631 (S5-N2)", sec(10007830),
    [SIGN + ".", 'Have a customer created for this test, "ST-TP11-5 Shop", saved with only its name, so it has no address yet.',
     'Have an Estimate work order for "ST-TP11-5 Shop" created for this test whose Ship To is a one-off address "ST-TP11-5 Site" at 615 Ellis Street, Kelowna, British Columbia V1Y 1Z7, Canada (work order ST-TP11-5).',
     "After the Ship To was set, a line was added to work order ST-TP11-5, so it has an earlier version made while the customer had no address.",
     'After that, the customer\'s own address was filled in with another place: 1615 Bernard Avenue, Kelowna, British Columbia V1Y 6R9, Canada.'],
    [(OPENWO("ST-TP11-5"), "Work order ST-TP11-5 opens."),
     ("Click the three dots at the top right of the work order (on its Lines tab).", "The menu opens."), ('Click "Audit Log".', 'The "Work Order Log" window opens.'),
     ("Click the clock icon on the row for the version made just after the Ship To was set.", "That version opens in history mode."),
     (CARD, 'The card shows a read-only "Ship To" field reading "ST-TP11-5 Site": the customer\'s own address is 1615 Bernard Avenue.')],
    "Today's test proves the field hides when the addresses match. This is the other half: it must show when they differ.", PRD + "S5-N2; tech plan D45")

json.dump(D, open(HERE + "/DRAFTS-TP11.json", "w"), indent=1, ensure_ascii=False)
json.dump({k: {"fields": {"title": v["title"], "custom_preconds": v["preconditions"], "custom_steps": v["steps"], "custom_expected": v["expected"]}} for k, v in D.items()}, open(HERE + "/authoring/proposals.json", "w"), indent=1, ensure_ascii=False)
json.dump([{"id": k, **{f: v[f] for f in ("title", "preconditions", "steps", "expected")}} for k, v in D.items()], open(HERE + "/drafts-as-cases.json", "w"), indent=1, ensure_ascii=False)
print(len(D), [(k, v["kind"], v["section_id"]) for k, v in D.items()])
