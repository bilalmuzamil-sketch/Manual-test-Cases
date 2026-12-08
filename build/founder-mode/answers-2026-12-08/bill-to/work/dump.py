import json, re, html, sys
def plain(h):
    h = re.sub(r'<img[^>]*>', '', h or "")
    h = re.sub(r"</(li|p)>", "\n", h); h = re.sub(r"<li>", "  - ", h); h = re.sub(r"<[^>]+>", "", h)
    return re.sub(r"\n+", "\n", html.unescape(h)).strip()
live=json.load(open('bill-to/tms-live-2026-12-08b.json')); out=open(sys.argv[1],'w')
for c in live:
    out.write(f"=== {c['id']} | by={c['created_by']} upd={c['updated_by']} | v={c['version_no']} | sec={c['section_id']} | refs={c['refs']} | {c['updated_at']}\nTITLE: {c['title']}\nPRE:\n{plain(c['preconditions'])}\nSTEPS:\n{plain(c['steps'])}\nEXP:\n{plain(c['expected'])}\n\n")
print(len(live))
