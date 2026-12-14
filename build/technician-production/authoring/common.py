"""Shared plain wording for the Technician Production cases. "§" becomes the case's own record prefix (e.g. TP-S4-1)."""
# ---- sign-in lines: exact permissions in the PRD's words (Rule 117 seventeenth amendment) ---------------------------------------
def signin(*perms, lacks=None, where="at the test location"):
    s = "Sign in as a user whose role has " + join(perms)
    if lacks: s += " but not " + join(lacks if isinstance(lacks, (list, tuple)) else [lacks], "or")
    return s + f", {where}."
def join(x, w="and"):
    x = list(x)
    return x[0] if len(x) == 1 else ", ".join(x[:-1]) + f" {w} " + x[-1]

PA = "'Page Access → Reports'"
FULL = "'Work Orders → View mode → Full View'"
TECHV = "'Work Orders → View mode → Tech view'"
FIN = "'See Financial Data'"
WOV = "'Work Orders → View'"
CUSV = "'Customers → View'"
LINES_EDIT = "'Work order lines → Create & Edit'"   # role screen grid row "Work order lines", column "Create & Edit" (ShopView PermissionGrid.vue)
INVOICE = "'Invoicing & payments → Create & Edit'"   # Create invoice needs it and See Financial Data (useCreateInvoiceGate.ts)
SET_SERVICE = "'Settings → Service'"   # Labor Rates sits in the Service settings group (PageAndSettingsToggles.vue)
MIDDAY = ("Every clock record, Complete mark and invoice named below is made at about midday (12:00) test location time, so none can "
          "fall on the day before or after. Every day named below is the test location's own date, in its time zone.")
REP = signin(PA)
REP_FULL = signin(PA, FULL)
REP_ALL = signin(PA, FULL, FIN, WOV, CUSV)

# ---- shared preconditions --------------------------------------------------------------------------------------------------------
DESK = "Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode."
FRESH = ("Use a browser that has not opened Technician Production before (or clear this site's stored data), so the report opens on "
         "its first-time tab.")
CLOCK_HOW = ("(clock in and out on the line with Clock In in the top bar, then in Reports → Timesheet Activities edit that record so it "
             "runs exactly the time given)")
def techs(*names):
    q = ", ".join(f'"§ {n}"' for n in names)
    one = len(names) == 1
    return (f"Have {'a technician' if one else 'technicians'} {q}: active staff member{'' if one else 's'} at this location with "
            f"Time Clock on.")
def cust(name="Customer"): return f'Have a customer named "§ {name}".'
def wo(line="Line 1", est="3.00", labor="360.00", parts="200.00", extra="", num="1", customer="Customer"):
    s = (f'Have work order {num} for "§ {customer}" at this location with one approved line, "§ {line}": Estimated time {est} hours, '
         f"labor ${labor}")
    s += f" and parts ${parts}" if parts else " and no parts"
    return s + (f", {extra}" if extra else "") + "."
def clocked(*pairs, line="Line 1"):
    parts = [f"§ {n} clocked into \"§ {line}\" for exactly {h} hour{'s' if h != '1.00' else ''}" for n, h in pairs]
    return (join(parts) + " today " + CLOCK_HOW + ".")
def assigned(*names, line="Line 1"):
    return f'"§ {line}" is assigned to {join(["§ " + n for n in names])} and nobody clocked it.'
def complete(line="Line 1"): return f'"§ {line}" is marked Complete today.'
def invoiced(num="1"): return f"Work order {num} is invoiced today (status Invoiced)."
def labor_rate(name, rate): return f'Have a labor rate named "§ {name}" at ${rate} per hour at this location.'

# ---- shared steps --------------------------------------------------------------------------------------------------------------
MENU = "Click Reports in the top menu."
OPEN = "Click Technician Production in the Performance group."
OPEN2 = [MENU, OPEN]
OPEN2_R = [["The Reports menu opens."], ['The "Technician Production" report opens on the Completed tab.']]
INV_TAB = "Click the Invoiced tab."
COM_TAB = "Click the Completed tab."
def expand(name): return f"Click the chevron on the § {name} row."
def row(name): return f"The § {name} row"
RELOAD = "Reload the page."
TECH_CHIP = "Click the Technician chip."
LR_CHIP = "Click the Labor Rate chip."
LOC_CHIP = "Click the Location chip."
DATE_CHIP = "Click the Date chip."
HOURS_CHIP = "Click the Hours chip."
LINES_CHIP = "Click the Lines chip."
MORE = "Click the three dots at the top right of the report."

# ---- narrowing the Technician list (Totals cases) -----------------------------------------------------------------------------
def only(*names):
    return f"In the Technician list, leave only {join(['§ ' + n for n in names])} selected (clear every other technician)."
CLOSE = "Press Escape to close the panel."
def only_loc(*names):
    return f"In the Location list, leave only {join(['§ ' + n for n in names])} selected."
def only_lr(*names):
    return f"In the Labor Rate list, leave only {join(['§ ' + n for n in names])} selected."
def only_r(*names):
    return [["The Technician panel opens with every technician selected."],
            [f"Only {join(['§ ' + n for n in names])} are selected." if len(names) > 1 else f"Only § {names[0]} is selected."],
            [f"The table shows only the {join(['§ ' + n for n in names])} row{'s' if len(names) > 1 else ''} and the Totals row."]]
NARROW = lambda *n: [TECH_CHIP, only(*n), CLOSE]
COLSEL = "Click Column Selection."
