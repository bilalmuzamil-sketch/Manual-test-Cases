#!/usr/bin/env python3
"""recall_reminder.py — looks saved learnings up BY ITSELF at the moment they are needed (QA lead 28 Dec 2026: "retrieving from learning everytime that information is needed is MUST"; Rule 184).
Runs as a hook (.claude/settings.json):
  PostToolUse Bash   when a command's output carries a failure (Error, ✘, refused, not found, timed out, HTTP 4xx/5xx …), the failing words are searched in the learned stores and the best notes go into the context
  UserPromptSubmit   every message of the QA lead is searched the same way (automatic notifications are skipped)
A note is shown once per session. Every reminder is written to .git/recall-reminders.log. Silent when nothing fits; never blocks. OFF: RECALL_REMINDER=0
Try by hand:  python3 build/testing-tools/recall_reminder.py --text "Labor type not found for this workplace"  (as a failure) or --prompt "<his words>"  """
import json, os, re, subprocess, sys, datetime
T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
STORES = {'learning', 'playbook', 'digest', 'map', 'site'}
FAIL = re.compile(r"(\bError\b\s*:|\bERROR\b|Exception\b|✘|^\s*FAILED|\bHTTP [45]\d\d|\b(?:400|401|403|404|405|409|413|422|429|500|502|503|504)\b.{0,30}(?:\{|error|answer|denied)|\brefused\b|\bnot found\b|\bdenied\b|\btimed? ?out\b|\bTimeout\b|\bexpired\b|\bcannot\b|\bcould not\b|\bdoes not (?:exist|compile)\b|\bNo such\b|\bnot allowed\b|\binvalid\b)", re.I)
NOISE = re.compile(r"(✘\s+\d+ tests/|\b0 failed\b|errors? \[\]|errors? 0\b|no error|shopchat|shopcoach|^\s*(?:##|\||- |\d+[:-]|>|\*)|\.md[:\-]\d+)", re.I)
READS = re.compile(r"(recall\.py|recall_reminder|prove_recall|find_ruling|learning_gate|plain_check|waiting_on_you|selftest_workspace|(?:sed -n|cat|head|grep)[^|;&]*\.(?:py|ts|sh|mjs))")
def clean(t):
    t = re.sub(r'\x1b\[[0-9;]*[A-Za-z]', '', t); t = re.sub(r'https?://\S+|/[\w./-]{12,}|[0-9a-f]{8}-[0-9a-f-]{20,}|x\d{4,}\b|@c\d+|\b\d[\d.,:]*(?:ms|s|m)?\b|[A-Za-z0-9+/=_-]{36,}', ' ', t); return re.sub(r'[^\w /.\'-]+', ' ', t)
def look(q, best, least, seen, stores=STORES):
    import recall
    ws = [w for w in dict.fromkeys(recall.words(clean(q))) if len(w) > 2 and w not in {'error', 'errors', 'errored', 'pre', 'tohavetext', 'locator', 'element', 'expect', 'failed', 'found', 'expected', 'received', 'test', 'tests', 'line', 'spec', 'log', 'call', 'waiting', 'please', 'also', 'you', 'now', 'have', 'all', 'and'}]
    if len(ws) < 2: return [], ''
    q = ' '.join(ws[:16]); out = []
    for v, kind, f, l, t, sn in recall.results(q, stores):
        k = (re.search(r'\bL\d{4}\b', t) or re.search(r'\(?(L\d{4})\)?', sn) or [f'{f}:{l}'])[0]
        if v < least or len(out) >= best: break
        if k in seen or any(k == o[0] for o in out): continue
        out.append((k, v, f'{f}:{l}', t[:110], sn[:210]))
    return out, q
def main():
    if os.environ.get('RECALL_REMINDER') == '0': return 0
    os.nice(5); hand = None; ev = {}
    if len(sys.argv) > 2 and sys.argv[1] in ('--text', '--prompt'): hand = sys.argv[1]; text = sys.argv[2]
    else:
        try: ev = json.load(sys.stdin)
        except Exception: return 0
    name = 'UserPromptSubmit' if hand == '--prompt' else 'PostToolUse' if hand else ev.get('hook_event_name', '')
    git = subprocess.run(['git', '-C', T, 'rev-parse', '--absolute-git-dir'], capture_output=True, text=True).stdout.strip() or '/tmp'
    sf = '/tmp/recall-seen-' + re.sub(r'[^\w-]', '', str(ev.get('session_id', 'hand')))[:40]; seen = set(open(sf).read().split('\n')) if not hand and os.path.exists(sf) else set()
    if name == 'UserPromptSubmit':
        if not hand: text = ev.get('prompt', '')
        if re.search(r'SYSTEM NOTIFICATION|<task-notification>|<wake |^Tool loaded', text[:3000]) or len(text) < 12: return 0
        mine = re.sub(r'<system-reminder>.*?</system-reminder>', '', text, flags=re.S)[:1500]; got, q = look(mine, 2, 4, seen, {'map'}); more, q2 = look(mine, 3, 6.3, seen); got += [m for m in more if m[0] not in {g[0] for g in got}]; q = q or q2; why = 'His message'
    else:
        if not hand:
            if READS.search(str((ev.get('tool_input') or {}).get('command', ''))): return 0
            r = ev.get('tool_response') or ev.get('error') or ''; text = '\n'.join(str(r.get(k, '')) for k in ('stdout', 'stderr')) if isinstance(r, dict) else str(r)
        bad = [l for l in text[-60000:].split('\n') if FAIL.search(l[:600]) and not NOISE.search(l[:600])] if not hand else [text]
        if not bad: return 0
        pick = list(dict.fromkeys(clean(l)[:260].strip() for l in bad)); got, q = look(' '.join(pick[:3]), 3, 5, seen); why = 'A failure in the last command'
    if not got: return 0
    msg = f'RULE 184 — ALREADY KNOWN? {why} was looked up in the saved learnings ("{q[:120]}"). Read what fits BEFORE finding it out again; if one of these is the answer, use it and say so:\n' + '\n'.join('- ' + ('' if k == p else k + ' ') + f'({p}) {t}\n    {s}' for k, v, p, t, s in got)
    if hand: print(msg); return 0
    open(sf, 'a').write('\n'.join(g[0] for g in got) + '\n'); open(f'{git}/recall-reminders.log', 'a').write(f'{datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d %H:%M} {name} | {q[:100]} | {", ".join(g[0] for g in got)}\n')
    print(json.dumps({'hookSpecificOutput': {'hookEventName': name, 'additionalContext': msg}})); return 0
if __name__ == '__main__':
    try: sys.exit(main())
    except Exception as e: print(f'recall_reminder: {e}', file=sys.stderr) if len(sys.argv) > 1 else None; sys.exit(0)
