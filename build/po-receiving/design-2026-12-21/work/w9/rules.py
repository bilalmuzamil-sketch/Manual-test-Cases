import re
NAMES=r"(Dana Wells|Sam Kerr|Priya Rao|Morgan Bell|Alex Ruiz|Jo Patel|Casey Moore|Gus Ford|Kristin|Northern Haul|Valley Diesel|Day & Ross|Purolator|Prairie Freight|Kenworth|Freightliner|Peterbilt|Volvo|Mack|International|Western Star|Napa|NAPA|Northline|FleetPride|TruckPro)"
def base_rules(t,f):
    s=t.strip()
    if re.match(r'^\d+(\.\d+[a-z]?)? .{0,60}…$',s) or re.match(r'^(Flow \d+:|\d{1,2} [A-Z])',s) and len(s)<60 and f!='project/Main.dc.html':
        return ('OUT-OF-SCOPE','prototype bar: flow page name or board title')
    if re.match(r'^\d{1,2}\.\d{1,2}[a-z]? ',s):
        return ('CAPTION','board caption or board title')
    if s in ('All screens','Previous screen','Next screen','PRD-27 master prototype (Design rebuild)','PRD-27 master prototype'):
        return ('OUT-OF-SCOPE','prototype bar')
    if re.search(r'prototype|simulation|not in ShopView|Master engine|Make the next .* fail|Part a teammate orders|A teammate orders a',s,re.I):
        return ('OUT-OF-SCOPE','prototype-only control or simulation panel text (pattern report item 13; not in ShopView)')
    if re.match(r'^(Select all in|Expand or collapse|Select|Open|Sort by|Remove|Receive|Cost for|Order qty for|Qty for|Sell price for|Vendor for|Description for|Part number for|Actions for|Qty Received for|Core for) \S',s) and len(s)<70:
        return ('ARIA','accessible name / hover title of a row control')
    if re.match(r'^(\d{4} )?(Kenworth|Freightliner|Peterbilt|Volvo|Mack|International|Western Star)\b',s): return ('DATA','sample vehicle')
    if re.search(NAMES,s) and len(s)<60: return ('DATA','sample person, vendor, customer or vehicle name')
    if re.match(r'^Shelf [A-Z] ?\d',s): return ('DATA','sample bin location')
    return None
