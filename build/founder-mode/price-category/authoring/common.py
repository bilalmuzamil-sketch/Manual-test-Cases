"""Shared plain wording for the Fixed Rules cases. "§" becomes the case's own record prefix (e.g. PC-S3-4)."""
SP = "'Settings - Parts'"          # PRD v23 Story 3 prerequisite: "which is how it reads on the permissions screen"
FIN = "'See Financial Data'"       # Tiered Pricing PRD S16-R11: without it Settings › Pricing shows only the Fixed Rules tab


def signin(*perms, lacks=None, where="at the test location"):
    s = "Sign in as a user whose role has " + join(perms)
    if lacks: s += " but not " + join(lacks if isinstance(lacks, (list, tuple)) else [lacks], "or")
    return s + f", {where}."


def join(x, w="and"):
    x = list(x)
    return x[0] if len(x) == 1 else ", ".join(x[:-1]) + f" {w} " + x[-1]


OWN = "at a location named \"§ Location\" that has no fixed rules except the ones below (fixed rules belong to one location)"
SIGN = signin(SP)
SIGN_OWN = signin(SP, where=OWN)
SIGN_FIN = signin(SP, FIN)
SIGN_FIN_OWN = signin(SP, FIN, where=OWN)
DESK = "Use a desktop browser window about 1,600 px wide."
LEFT = "Before you start, be on any page other than Settings › Pricing, with the Fixed Rules search box empty."


def rules(rows, where="this location"):
    """rows: (part number, category, price). Returns the precondition bullets that make them."""
    cats = []
    for _, c, _ in rows:
        if c not in cats: cats.append(c)
    out = [("Have categories named " if len(cats) > 1 else "Have a category named ") + join([f'"{c}"' for c in cats]) + "."]
    out.append(f"Have inventory parts at {where}, each in its category: "
               + join([f'"{p}" (category "{c}")' for p, c, _ in rows]) + ".")
    out.append(f"Have a fixed rule at {where} for each of these parts, at the price shown: "
               + join([f'"{p}" ${pr}' for p, _, pr in rows])
               + " (make each one with Add fixed rule on the Fixed Rules tab: pick the category, pick the part, type the fixed price, "
                 "click Save & close).")
    return out


OPEN = ["Open Settings.", "Click Pricing in the Parts group of the Settings menu.", "Click the Fixed Rules tab."]
OPEN_R = [["The Settings page opens."], ["The Pricing page opens."],
          ["The Fixed Rules tab opens and lists this location's fixed rules, with the columns Part number, Category and Fixed price."]]
OPENS_SORTED = "The list is in Part number order, A to Z, and the Part number header shows an up arrow."


def hdr(h): return f"Click the {h} column header."
