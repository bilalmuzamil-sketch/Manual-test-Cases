"""Plain-text dump of the 366 live Bill To cases (tms-live-2026-12-08.json) for scripted checks. Read only."""
import json, re, html, os
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(f"{H}/../..")
def plain(h):
    h = re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>', r'[img \1]', h or ""); h = re.sub(r"<img[^>]*>", "[img]", h)
    h = re.sub(r"</(li|p)>", "\n", h); h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"[ \t]+", " ", html.unescape(h)).strip()
out = [{"id": c["id"], "sec": c["section_id"], "by": c["created_by"], "upd": c["updated_by"], "ver": c["version_no"], "title": c["title"],
        "refs": c["refs"], "pre": plain(c["preconditions"]), "steps": plain(c["steps"]), "exp": plain(c["expected"])}
       for c in json.load(open(f"{B}/tms-live-2026-12-08.json"))]
json.dump(out, open(f"{H}/plain.json", "w"), indent=0)
print(len(out))
