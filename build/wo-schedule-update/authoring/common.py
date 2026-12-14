"""Shared plain wording for the Work Order / Scheduler Relationship cases. "§" becomes the case's own record prefix (e.g. WSR-S1-3)."""
# ---- sign-in lines: exact permissions in the PRD's words (Rule 117 seventeenth amendment) ---------------------------------------
def signin(*perms, lacks=None):
    s = "Sign in as a user whose role has " + _join(perms)
    if lacks: s += " but not " + _join(lacks if isinstance(lacks, (list, tuple)) else [lacks], "or")
    return s + ", at the test location."
def _join(x, w="and"):
    x = list(x)
    return x[0] if len(x) == 1 else ", ".join(x[:-1]) + f" {w} " + x[-1]

WOV, WOE = "Work orders → View", "Work orders → Create & Edit"
SCV, SCE = "Schedule → View", "Schedule → Create & Edit"
SET = "Settings → App Settings"
ALL = signin(WOV, WOE, SCV, SCE, SET)
WO_EDIT = signin(WOV, WOE)
WO_SCHED = signin(WOV, WOE, SCV, SCE)

# ---- shared preconditions --------------------------------------------------------------------------------------------------------
WIDE = "Use a desktop browser window at least 1024 px wide, so the display switcher (List, Tech View, Board View) shows on Work Orders."
LIGHT = "Use light mode."
def techs(*letters):
    names = ", ".join(f'"§ Tech {l}"' for l in letters)
    one = len(letters) == 1
    return (f"Have {'a technician' if one else 'technicians'} {names}: active staff member{'' if one else 's'} at this location with Time Clock on "
            f"and a Role other than Office User or Time Clock User.")
def cust(): return 'Have a customer named "§ Customer".'
def wo(desc="", lines=2, lead=None, status="Approved"):
    ln = ", ".join(f'"§ Line {i}"' for i in range(1, lines + 1))
    s = f'Have a work order for "§ Customer" in {status} status with {lines} approved line{"s" if lines > 1 else ""} ({ln})'
    s += f', led by "§ Tech {lead}"' if lead else ", with no lead technician"
    return s + (f", {desc}" if desc else "") + "."
def sync(on): return f'Make sure "Sync colors with work orders" is {"on" if on else "off"} in the Schedule\'s View options at this location.'
TZ = ("Make sure the location's time zone is set (for example Eastern Time). Every day named below is the location's own date, and every "
      "shift starts at 12:00 noon so that no shift sits near midnight.")
ORDER_DEFAULT = 'Make sure the color order is the default: open "Change color" on any work order and, if a "Reset order" link shows, click it.'
NAMES_DEFAULT = "Make sure no color has been renamed at this location: every color in the Change color list shows its plain name (Blue, Green, Red and so on)."

# ---- shared steps --------------------------------------------------------------------------------------------------------------
OPEN_WO = "Open Work Orders."
CLICK_ALL = "Click the All tab."
LIST = "Click List in the display switcher at the right of the toolbar."
BOARD = "Click Board View in the display switcher at the right of the toolbar."
TECH = "Click Tech View in the display switcher at the right of the toolbar."
SEARCH = 'Type "§ Customer" in Search.'
ROW_MENU = "Click the ⋯ in the work order's row (last column; it shows when you point at the row)."
CARD_MENU = "Click the ⋯ on the work order's card (it shows when you point at the card)."
TROW_MENU = "Click the ⋯ in the work order's Tech View row (it shows when you point at the row)."
CHANGE_COLOR = 'Click "Change color".'
SAVE = "Click Save."
SCHED = "Click Schedule in the top menu."
VIEWOPT = "Click View options in the Schedule toolbar."
RELOAD = "Reload the page."
