"""Every on-screen word of the 60 design pictures, from the two transcription files (Words-on-screen sections only; Caption, Look and
Differences lines are the transcriber's notes, not screen text). Quoted strings are kept whole; table rows (cells split on |) are kept
cell by cell, so every sample value is classified too. Writes screen-words.json: text -> list of entry numbers."""
import re, json, os
H = os.path.dirname(os.path.abspath(__file__)); SRC = f"{H}/../sources"
W = {}
for fn in sorted(os.listdir(SRC)):
    if not fn.startswith("DESIGN-IMAGE-TRANSCRIPTION"): continue
    for blk in re.split(r"\n(?=### \d+\.)", open(f"{SRC}/{fn}").read()):
        m = re.match(r"### (\d+)\.", blk)
        if not m: continue
        n = m.group(1)
        body = blk.split("**Words on screen", 1)[1] if "**Words on screen" in blk else ""
        body = body.split("**Look", 1)[0]
        for line in body.split("\n")[1:]:
            line = line.strip()
            if not line: continue
            for q in re.findall(r'"([^"]+)"', line): W.setdefault(q.strip(), set()).add(n)
            if "|" in line:
                core = re.sub(r"^[-\d.\s]*\d+[.:]\s*", "", line.lstrip("- "))
                for cell in core.split("|"):
                    c = re.sub(r"\((blank|cut|cut by column width|not reliably readable)[^)]*\)", "", cell).strip().strip('"').strip()
                    if c and not re.fullmatch(r"\W*", c): W.setdefault(c, set()).add(n)
W = {k: sorted(v, key=int) for k, v in sorted(W.items())}
json.dump(W, open(f"{H}/screen-words.json", "w"), ensure_ascii=False, indent=0)
print("distinct on-screen texts", len(W))
