#!/usr/bin/env python3
"""question_gate.py: no question for a developer or product owner is drafted until its proof is on file (L0065).
On 23 Dec 2026 two questions for a developer were drafted and both were wrong. This gate reads a claim file and checks
the proof itself: evidence files must exist and must CONTAIN the words quoted from them.
  python3 build/testing-tools/question_gate.py --new > claim.json      then fill it in
  python3 build/testing-tools/question_gate.py --check claim.json      exit 0 = may be drafted, 1 = must not
  python3 build/testing-tools/question_gate.py --seal claim.json text  passes the check, then ties the claim to that exact text
  python3 build/testing-tools/question_gate.py --no-question text "why" for a message that asks nothing (refused if it asks)
The text file holds the exact message (.txt/.md), or for a question page the exact fields being written (.json).
build/testing-tools/question_block.py (a hook, Rule 127) lets a message or page question out only with one of the last two.
"""
import datetime, glob, hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unblock_check
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOG = "build/question-log.jsonl"
CLAIMS = "build/**/questions/*claim*.json"
ASKS = re.compile(r"\?|\b(please confirm|can you confirm|let me know|tell me (if|whether|why|what)|is (this|it|that) (right|correct|expected|intended|a bug)|"
                  r"should (it|this|we|they)|do you know|could you|can you|would you|wondering|not sure (if|whether|why))\b", re.I)
NEW = {"question": "", "for": "developer | product owner", "facts": [{"fact": "", "how": "seen on the site | read in the code", "file": "", "words": ""}],
 "times_seen": 0, "control": {"what": "the same thing working somewhere", "file": "", "words": ""},
 "requirement": {"file": "", "words": ""}, "searched": {"notes": "", "requirements": "", "answered questions": "", "slack": ""},
 "without_the_feature": {"does_the_same": None, "how_checked": "", "where": ""},
 "deliberate": {"is_deliberate": None, "how_checked": "", "where": ""}, "why_this_person": "", "why_i_could_be_wrong": "", "how_ruled_out": "", "unblock": unblock_check.NEW}
N = lambda s: re.sub(r'[\W_]+', ' ', s.lower()).strip()
def leaves(x):
    if isinstance(x, dict): return [y for k in sorted(x) for y in leaves(x[k])]
    if isinstance(x, list): return [y for v in x for y in leaves(v)]
    return [] if x is None else [str(x)]
def digest(text): return hashlib.sha256(re.sub(r"\s+", " ", text).strip().encode()).hexdigest()
def text_of(path):
    raw = open(path).read()
    return "\n".join(leaves(json.loads(raw))) if path.endswith(".json") else raw
def asks(text): return bool(ASKS.search(re.sub(r"https?://\S+", " ", text)))
def cleared(text):
    """(True, how) when this exact text was sealed to a claim that STILL passes, or logged as asking nothing; else (False, why)."""
    d = digest(text)
    for f in sorted(glob.glob(CLAIMS, recursive=True)):
        try: c = json.load(open(f))
        except ValueError: continue
        if d in (c.get("sealed_text") or []):
            bad = check(c)
            return (not bad, f if not bad else f"{f} no longer passes: " + "; ".join(bad))
    if os.path.isfile(LOG) and any(json.loads(l)["text"] == d for l in open(LOG) if l.strip()):
        return (False, "it was logged as asking nothing, but it asks something") if asks(text) else (True, LOG)
    return False, "no proved claim is tied to this exact text"
def proof(e, name, bad):
    f, w = (e or {}).get("file", ""), (e or {}).get("words", "")
    if not f or not os.path.isfile(f): bad.append(f"{name}: no such proof file ({f or 'none named'})")
    elif len(N(w)) < 8 or N(w) not in N(open(f, errors='ignore').read()): bad.append(f"{name}: the quoted words are not in {f}")
def check(c):
    bad = []; dev = c.get("for") == "developer"
    if c.get("for") not in ("developer", "product owner"): bad.append("for: say developer or product owner")
    if len(c.get("question", "")) < 20 or "?" not in c.get("question", ""): bad.append("question: missing, or not a question")
    if not c.get("facts"): bad.append("facts: none listed")
    for i, f in enumerate(c.get("facts") or [], 1):
        proof(f, f"fact {i}", bad)
        if f.get("how") != "seen on the site": bad.append(f"fact {i}: only read in the code or assumed; see it on the site or take it out of the question")
    if (c.get("times_seen") or 0) < 2: bad.append("times_seen: must be seen at least twice, on separate records")
    proof(c.get("control"), "control", bad); proof(c.get("requirement"), "requirement", bad)
    for k in NEW["searched"]:
        if len((c.get("searched") or {}).get(k, "")) < 10: bad.append(f"searched: {k} not searched (write what was searched and found)")
    for k, y in (("without_the_feature", "does_the_same"), ("deliberate", "is_deliberate")):
        d = c.get(k) or {}
        if d.get(y) not in (True, False) or len(d.get("how_checked", "")) < 10 or len(d.get("where", "")) < 5: bad.append(f"{k}: not checked")
        elif d[y] and dev: bad.append(f"{k}: yes, so this is not a developer's mistake; at most a product owner's decision")
    for k in ("why_this_person", "why_i_could_be_wrong", "how_ruled_out"):
        if len(c.get(k, "")) < 20: bad.append(f"{k}: not answered")
    return bad + unblock_check.check(c.get("unblock"))  # Rule 131: our own routes first
if __name__ == "__main__":
    if sys.argv[1:] == ["--new"]: print(json.dumps(NEW, indent=1)); sys.exit(0)
    a = sys.argv[1:]
    if len(a) == 3 and a[0] in ("--seal", "--no-question"): a[1:] = [os.path.abspath(a[1]), os.path.abspath(a[2]) if a[0] == "--seal" else a[2]]
    elif len(a) == 2 and a[0] == "--check": a[1] = os.path.abspath(a[1])
    else: sys.exit(__doc__)
    os.chdir(ROOT)
    if a[0] == "--no-question":
        t = text_of(a[1])
        if asks(t): sys.exit("REFUSED: this text asks something; it needs a claim (--new, --check, --seal)")
        if len(a[2]) < 10: sys.exit("REFUSED: say why it asks nothing")
        open(LOG, "a").write(json.dumps({"date": str(datetime.date.today()), "text": digest(t), "why": a[2]}) + "\n"); print("LOGGED: asks nothing"); sys.exit(0)
    c = json.load(open(a[1])); b = check(c)
    if a[0] == "--seal" and not b:
        c["sealed_text"] = sorted(set(c.get("sealed_text") or []) | {digest(text_of(a[2]))})
        json.dump(c, open(a[1], "w"), indent=1, ensure_ascii=False); print("SEALED to this exact text")
    print("\n".join("NOT READY  " + x for x in b) or "PROVED: the question may be drafted (his yes is still needed to send or post it)"); sys.exit(1 if b else 0)
