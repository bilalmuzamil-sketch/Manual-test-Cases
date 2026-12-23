#!/usr/bin/env python3
"""question_block.py: the automatic block of Rule 127, run by .claude/settings.json before every Slack message, Slack draft,
scheduled Slack message and every write to a "questions/..." document of a question page.
It refuses unless question_gate.py has tied a proved claim to that EXACT text, or the text was logged as asking nothing.
Anything it cannot read is refused too. Try it: python3 build/testing-tools/question_block.py --selftest
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import question_gate as g
def texts(name, i):
    """The texts this call would put in front of someone; [] when the call is none of our business."""
    if "slack" in name.lower(): return [i.get("message") or ""]
    out = []
    if name.endswith("db_str_replace"):
        if i.get("path", "").lstrip("/").startswith("questions/"): out.append(i.get("new_str", ""))
    for o in (i.get("ops") or []) + (i.get("files") or []):
        if o.get("path", "").lstrip("/").startswith("questions/") and o.get("op") != "delete":
            out.append("\n".join(g.leaves(json.load(open(o["file_path"])) if "file_path" in o else o.get("data"))))
    return out
def refuse(why):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason":
        "BLOCKED by Rule 127 (no unproved question leaves this session): " + why + ". A question: question_gate.py --new, --check, then "
        "--seal <claim> <text file>. A message that asks nothing: question_gate.py --no-question <text file> \"why\"."}}))
def main(raw):
    try:
        os.chdir(g.ROOT); d = json.loads(raw)
        for t in texts(d["tool_name"], d.get("tool_input") or {}):
            ok, why = g.cleared(t)
            if not ok: return refuse(why)
    except Exception as e: refuse(f"the call could not be checked ({type(e).__name__}: {e})")
def selftest():
    import contextlib, io
    def denied(name, inp):
        b = io.StringIO()
        with contextlib.redirect_stdout(b): main(json.dumps({"tool_name": name, "tool_input": inp}))
        return "deny" in b.getvalue()
    S, D = "mcp__Slack__slack_send_message", "mcp__claude-artifacts__db_write"
    q = "Is Schedule, Create & Edit meant to let a person add an address?"
    T = [("unproved question as a Slack draft", True, S + "_draft", {"message": q}), ("unproved question as a Slack message", True, S, {"message": q}),
         ("scheduled", True, "mcp__Slack__slack_schedule_message", {"message": q}), ("a statement nobody logged", True, S, {"message": "The build is on."}),
         ("new question on the page", True, D, {"ops": [{"op": "set", "path": "questions/q99", "data": {"question": q}}]}),
         ("edit of a page question", True, "mcp__claude-artifacts__db_str_replace", {"path": "questions/q51", "new_str": q}),
         ("unreadable file", True, D + "_files", {"files": [{"op": "set", "path": "questions/q99", "file_path": "/nope.json"}]}),
         ("the page's own heading", False, D, {"ops": [{"op": "merge", "path": "meta/page", "data": {"intro": "x"}}]}),
         ("removing a question", False, D, {"ops": [{"op": "delete", "path": "questions/q99"}]})]
    bad = 0
    os.chdir(g.ROOT)
    for what, want, n, i in T:
        got = denied(n, i); bad += got != want
        print("ok  " if got == want else "FAIL", "refused" if got else "let through", "-", what)
    sys.exit(1 if bad else 0)
if __name__ == "__main__":
    selftest() if sys.argv[1:] == ["--selftest"] else main(sys.stdin.read())
