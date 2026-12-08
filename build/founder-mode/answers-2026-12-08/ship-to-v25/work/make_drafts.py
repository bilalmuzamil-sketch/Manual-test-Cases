"""Drafts for Ship To PRD v25 (S3-N6 held vs one-off). Run from build/founder-mode. Writes only into answers-2026-12-08/ship-to-v25/."""
import json
OUT = "answers-2026-12-08/ship-to-v25/DRAFTS.json"
AUTO = "AUTOMATION: Not available on Build to test Yet - Last checked 12/8/2026"
FOLDER = "Founder Mode (September 2026) > Ship To > Add Address and Edit Address window"
P_CUST = "Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit'."
P_WO = "Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'."
P_ASSET = "Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit', and can open New Asset and Edit Asset."

def case(key, title, pre, pairs, refs, basis):
    return {"key": key, "action": "create", "tms_id": None, "folder_path": FOLDER, "title": title,
            "preconditions": pre, "steps": [s for s, _ in pairs],
            "expected": [{"step": i, "results": r} for i, (_, r) in enumerate(pairs, 1)],
            "automation": AUTO, "refs": refs, "pictures": [], "held": False, "hold_reason": "", "basis": basis, "no_manual": False}

def addr(name, street, city, zip_, prov="British Columbia"):
    return [(f'Type "{name}" in Name.', [f'Name shows "{name}".']),
            (f'Type "{street}" in Address 1.', [f'Address 1 shows "{street}".']),
            (f'Type "{city}" in City.', [f'City shows "{city}".']),
            (f'Pick "{prov}" in State/Province.', [f'State/Province shows "{prov}".']),
            (f'Type "{zip_}" in ZIP/Postal Code.', [f'ZIP/Postal Code shows "{zip_}".'])]

D = []
# (i) two held addresses in Edit Customer with one Name
D.append(case("ST-S3-40", "A second address held in Edit Customer with the same Name is refused",
    [P_CUST, 'Have a customer created for this test, "ST-S3-40 Shop", in Canada, with no saved Ship To addresses.'],
    [('Open the customer page of "ST-S3-40 Shop".', ["The customer page opens."]),
     ('Click "Edit Customer".', ["The Edit Customer window opens."]),
     ('Click the "Ship To" field.', ["The Ship To list opens."]),
     ('Click "Add Address".', ['The "Add Address" window opens.'])]
    + addr("ST-S3-40 Yard", "340 Bernard Avenue", "Kelowna", "V1Y 6P0")
    + [('Click "Save" in the Add Address window.', ["The Add Address window closes.",
         "The Edit Customer window stays open."]),
       ('Click the "Ship To" field.', ['The Ship To list opens with "ST-S3-40 Yard" listed.']),
       ('Click "Add Address".', ['The "Add Address" window opens.'])]
    + addr("ST-S3-40 Yard", "4340 Lakeshore Road", "Kelowna", "V1W 1X8")
    + [('Click "Save" in the Add Address window.', ['"Name already used" shows under Name: the address held above already has the Name "ST-S3-40 Yard", although Edit Customer is not saved yet.',
         "The Add Address window stays open."]),
       ('Change Name to "ST-S3-40 Lake Yard".', ['Name shows "ST-S3-40 Lake Yard".']),
       ('Click "Save" in the Add Address window.', ["The Add Address window closes and the Edit Customer window stays open."]),
       ('Click the "Ship To" field.', ['The list shows "ST-S3-40 Yard" and "ST-S3-40 Lake Yard", and "ST-S3-40 Yard" is listed once.'])],
    "SV-13629, SV-13627 (S3-N6 S1-R6)", ["S3-N6", "S1-R6", "Q27-a"]))
# (ii) held address in Edit Customer with a saved address's Name
D.append(case("ST-S3-41", "An address held in Edit Customer with a saved address's Name is refused",
    [P_CUST, 'Have a customer created for this test, "ST-S3-41 Shop", in Canada, with a saved Ship To address "ST-S3-41 Yard" at 341 Bernard Avenue, Kelowna, British Columbia V1Y 6P1.'],
    [('Open the customer page of "ST-S3-41 Shop".', ["The customer page opens."]),
     ('Click "Edit Customer".', ["The Edit Customer window opens."]),
     ('Click the "Ship To" field.', ['The Ship To list opens with "ST-S3-41 Yard" listed.']),
     ('Click "Add Address".', ['The "Add Address" window opens.'])]
    + addr("ST-S3-41 Yard", "4341 Lakeshore Road", "Kelowna", "V1W 1X6")
    + [('Click "Save" in the Add Address window.', ['"Name already used" shows under Name: the saved address already has the Name "ST-S3-41 Yard". The check comes now, not at the Edit Customer window\'s Save.',
         "The Add Address window stays open."]),
       ('Change Name to "ST-S3-41 Lake Yard".', ['Name shows "ST-S3-41 Lake Yard".']),
       ('Click "Save" in the Add Address window.', ["The Add Address window closes and the Edit Customer window stays open."]),
       ('Click the "Ship To" field.', ['The list shows "ST-S3-41 Yard" and "ST-S3-41 Lake Yard", and "ST-S3-41 Yard" is listed once.'])],
    "SV-13629, SV-13627 (S3-N6 S1-R6)", ["S3-N6", "S1-R6", "Q27-a"]))
# (iii) one-off address may use a saved address's Name
D.append(case("ST-S3-42", "A one-off address may use a Name a saved address already has",
    [P_WO, 'Have a customer created for this test, "ST-S3-42 Shop", in Canada, with a saved Ship To address "ST-S3-42 Yard" at 342 Bernard Avenue, Kelowna, British Columbia V1Y 6P2, and no default Ship To.',
     'Have an Estimate work order for "ST-S3-42 Shop" created for this test whose Ship To reads "This customer" (work order ST-S3-42).'],
    [('Open work order ST-S3-42.', ["Work order ST-S3-42 opens."]),
     ('Expand the Customer card.', ['The Customer card\'s expanded section shows and the "Ship To" field reads "This customer".']),
     ('Click the "Ship To" field.', ['The Ship To list opens with "ST-S3-42 Yard" listed.']),
     ('Click "Add Address".', ['The Add Address window opens with "Save to this customer\'s Ship To addresses" ticked.']),
     ('Untick "Save to this customer\'s Ship To addresses".', ["The box is unticked."])]
    + addr("ST-S3-42 Yard", "4342 Lakeshore Road", "Kelowna", "V1W 1X7")
    + [('Click "Save".', ['The window closes with no "Name already used" message: a one-off address may use any Name.',
         'The "Ship To" field reads "ST-S3-42 Yard" with "4342 Lakeshore Road, Kelowna" under it, the one-off\'s street, not the saved address\'s 342 Bernard Avenue.']),
       ('Reload the page.', ["Work order ST-S3-42 opens again."]),
       ('Expand the Customer card, if it is collapsed.', ['The "Ship To" field still reads "ST-S3-42 Yard" with "4342 Lakeshore Road, Kelowna" under it: the one-off is saved on this work order.']),
       ('Click the "Ship To" field.', ['Right after the "ST-S3-42 Shop" row, a row reads "ST-S3-42 Yard" with "Kelowna, BC", a check mark and an edit icon: the one-off for this work order.',
         'The saved address "ST-S3-42 Yard" follows it without a check mark, and is listed once as a saved address.'])],
    "SV-13629, SV-13631 (S3-N6 S5-R5 S5-R6)", ["S3-N6", "S5-R5", "S5-R6", "S6-R2", "Q27-a"]))
# (iv) held address in Edit Asset with a saved address's Name
D.append(case("ST-S3-43", "An address held in Edit Asset with a saved address's Name is refused",
    [P_ASSET, 'Have a customer created for this test, "ST-S3-43 Shop", in Canada, with an asset "ST-S3-43 Unit" and a saved Ship To address "ST-S3-43 Site" at 343 Main Street, Vernon, British Columbia V1T 3C3.'],
    [('Open asset "ST-S3-43 Unit".', ["The asset page opens."]),
     ('Open Edit Asset.', ["The Edit Asset window opens."]),
     ('Click the "Ship To" field.', ['The list shows the customer row, "ST-S3-43 Site" and "Add Address".']),
     ('Click "Add Address".', ["The Add Address window opens."])]
    + addr("ST-S3-43 Site", "443 Main Street", "Vernon", "V1T 3C4")
    + [('Click "Save" in the Add Address window.', ['"Name already used" shows under Name: the saved address already has the Name "ST-S3-43 Site". The check comes now, not at the Edit Asset window\'s Save.',
         "The Add Address window stays open."]),
       ('Change Name to "ST-S3-43 North Site".', ['Name shows "ST-S3-43 North Site".']),
       ('Click "Save" in the Add Address window.', ['The Add Address window closes and the "Ship To" field reads "ST-S3-43 North Site".']),
       ('Click the "Ship To" field.', ['The list shows "ST-S3-43 Site" and "ST-S3-43 North Site", and "ST-S3-43 Site" is listed once.'])],
    "SV-13629, SV-13633 (S3-N6 S7-R5)", ["S3-N6", "S7-R5", "Q27-a"]))
json.dump(D, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(D), [ (d["key"], len(d["title"]), len(d["steps"])) for d in D])
