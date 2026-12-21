#!/usr/bin/env python3
"""PO-QUESTIONS-ALL-2026-12-21.md -> seed/qNNN.json (Ship To question-page schema) + img/ pictures from held drafts."""
import re, json, os, shutil
H = os.path.dirname(os.path.abspath(__file__)); PR = os.path.dirname(H); REPO = os.path.dirname(os.path.dirname(PR))
md = open(os.path.join(PR, "PO-QUESTIONS-ALL-2026-12-21.md"), encoding="utf-8").read()
md = md.split("## Appendix A")[0]
drafts = {c["key"]: c for c in json.load(open(os.path.join(PR, "drafts", "ALL-DRAFTS-2026-12-21.json")))}
STORY = {}
for c in drafts.values():
    fp = c.get("folder_path", "")
    STORY.setdefault(c["key"], fp.split(" > ", 1)[-1])
blocks = re.split(r"(?m)^## Question (\d+) — (.*)$", md)[1:]
out, probs, nimg = [], [], 0
LAB = [("ids", r"PRD ids"), ("held", r"Held cases"), ("squad", r"Feature squad"),
       ("dshow", r"The design shows"), ("prdsays", r"The PRD says|What the PRD says"),
       ("unclear", r"What is unclear|What the sources say|Unclear"),
       ("why", r"Why it matters(?: to a tester)?"),
       ("ans", r"Possible answers|Answers|Options|Choices"),
       ("rec", r"Recommended answer|Our recommendation|Recommendation|Recommended|Our suggestion")]
def parse(b):
    t = b.replace("**", "").replace("*", "")
    t = re.sub(r"(?m)^\s*-\s+(?=(?:" + "|".join(p for _, p in LAB) + r")\b)", "", t)
    pat = re.compile(r"(?m)(?:^|(?<=\n))\s*(?:" + "|".join(f"(?P<{k}>{p})" for k, p in LAB) + r")\s*[.:]\s*")
    segs, last, key = {}, 0, "pre"
    for m in pat.finditer(t):
        segs.setdefault(key, ""); segs[key] += t[last:m.start()]
        key = m.lastgroup; last = m.end()
    segs.setdefault(key, ""); segs[key] += t[last:]
    return {k: v.strip() for k, v in segs.items()}
OPT = re.compile(r"(?:^|\n|\s)\(?([a-f])\)\s+")
def options(txt):
    parts = OPT.split("\n" + txt)
    res = []
    for i in range(1, len(parts) - 1, 2):
        k, v = parts[i], re.sub(r"\s+", " ", parts[i + 1]).strip(" -;")
        res.append((k, v))
    return res
for i in range(0, len(blocks), 3):
    n, title, b = int(blocks[i]), blocks[i + 1].strip(), blocks[i + 2]
    b = b.split("\n---")[0]
    S = parse(b)
    if "held" in S and "\n" in S["held"].strip():
        h1, rest = S["held"].strip().split("\n", 1)
        S["held"] = h1
        if rest.strip(): S["unclear"] = (rest.strip() + " " + S.get("unclear", "")).strip()
    ids = re.sub(r"\s+", " ", S.get("ids", "")).strip(" .")
    held = re.findall(r"PR-[A-Z0-9]+(?:-[A-Z0-9]+)+", S.get("held", ""))
    parts_ = []
    if S.get("dshow"): parts_.append("The design shows: " + S["dshow"])
    if S.get("prdsays"): parts_.append(("The PRD says: " if S.get("dshow") or S.get("unclear") else "") + S["prdsays"])
    if S.get("unclear"): parts_.append(S["unclear"])
    unclear = re.sub(r"\s+", " ", " ".join(parts_)).strip()
    anstxt = S.get("ans", "")
    if not unclear:
        # unlabeled paragraph: text after the header bullets, before options
        pre = re.sub(r"(?s)^.*?(?:Held cases[^\n]*\n)", "", S.get("pre", "")) if S.get("pre") else ""
        unclear = re.sub(r"\s+", " ", pre).strip()
    why = re.sub(r"\s+", " ", S.get("why", "")).strip()
    if not anstxt:
        # options may sit inside 'why' or 'unclear' (inline "- a) ..." lines)
        for k in ("why", "unclear", "pre"):
            src = S.get(k, ""); m = re.search(r"(?m)^\s*-?\s*\(?a\)\s", src)
            if m:
                anstxt = src[m.start():]
                if k == "why": why = re.sub(r"\s+", " ", src[:m.start()]).strip()
                if k in ("unclear", "pre"): unclear = re.sub(r"\s+", " ", src[:m.start()]).strip()
                break
    opts = options(anstxt)
    rec = re.sub(r"\s+", " ", S.get("rec", "")).strip()
    rk = ""
    m = re.match(r"\(?([a-f])\)?(?![a-z])", rec)
    if m: rk = m.group(1)
    why_rec = re.sub(r"^\(?[a-f]\)?[.,:]?\s*(?:Reason:\s*)?", "", rec)
    if not rk:
        for k, v in opts:
            if re.search(r"\bRecommended\b", v):
                rk = k; why_rec = re.sub(r"^.*?\bRecommended\b\s*[:.]?\s*", "", v)
    opts = [(k, re.sub(r"\s*Recommended\s*[:.]?.*$", "", v).strip()) for k, v in opts]
    if not unclear: unclear = "The PRD reads: " + title + "."
    pass
    if n == 48 and not opts:  # old question 73 (renumbered 21 Dec 2026)
        opts = [("a", "Here is the list of reports and screens in scope, with their column names (please write them in the note)."),
                ("b", "Something else (please describe).")]
    if len(opts) == 1: opts.append((chr(ord(opts[0][0]) + 1), "Something else (please describe)."))
    if len(opts) < 2 or not rk or not unclear: probs.append(f"q{n}: opts={len(opts)} rec={rk!r} unclear={bool(unclear)}")
    pics = []
    for k in held:
        for p in (drafts.get(k, {}).get("pictures") or [])[:1]:
            if p not in pics and os.path.exists(os.path.join(REPO, p)): pics.append(p)
    pics = pics[:2]; web = []
    for p in pics:
        dst = "img/" + os.path.basename(p)
        if not os.path.exists(os.path.join(H, dst)): shutil.copy(os.path.join(REPO, p), os.path.join(H, dst)); nimg += 1
        m_ = re.match(r"flow\d+-(\d+)-(\d+[a-z]?)", os.path.basename(p))
        web.append({"src": dst, "board": (m_.group(1) + "." + m_.group(2)) if m_ else os.path.basename(p)[:20]})
    stories = sorted({STORY.get(k, "") for k in held if STORY.get(k)})
    q = {"area": "PO and Receiving", "story": (", ".join(stories) or "PRD " + ids)[:200], "title": title,
         "stem": title if title.endswith("?") else title + "?" if False else title,
         "options": [{"k": k, "t": t.strip(), "rec": k == rk, "why": why_rec if k == rk else ""} for k, t in opts],
         "context": (unclear + (" " if unclear else "") + ("Why it matters: " + why if why else "")).strip(),
         "where": "PRD v146 " + ids if ids else "PRD v146", "waiting": len(held), "n": n, "pictures": web, "held_cases": held}
    json.dump(q, open(os.path.join(H, "seed", f"q{n:03d}.json"), "w"), ensure_ascii=False, indent=1); out.append(q)
print("questions", len(out), "held total", sum(q["waiting"] for q in out), "with pictures", sum(1 for q in out if q["pictures"]), "imgs copied", nimg)
print("problems", len(probs)); [print(" ", p) for p in probs]
