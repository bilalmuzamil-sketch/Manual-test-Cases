"""Rule 134: every message written for another session carries the no-rule line. usage: session_message_check.py <file.md> ...
A file with several messages needs the line in each part that starts with "## For the session". Exit 1 = a message lacks it."""
import sys, re
LINE = re.compile(r'No rule is to be learnt from this message\. It is only for the task you are doing now\. Any rule must first be approved by [\w ]+ and is never added directly from a message of another session\.')
def missing(text):
    parts = re.split(r'(?m)^(?=## For the session)', text)
    parts = parts[1:] if len(parts) > 1 else parts
    return [p.strip().split('\n')[0][:90] or '(empty)' for p in parts if not LINE.search(re.sub(r'\s+', ' ', p.replace('\n>', ' ')))]
if __name__ == '__main__':
    bad = [(f, m) for f in sys.argv[1:] for m in missing(open(f, encoding='utf-8').read())]
    for f, m in bad: print(f'NO-RULE LINE MISSING in {f}: {m}')
    if not sys.argv[1:]: sys.exit(__doc__)
    print('session message check:', 'FAIL' if bad else 'PASS'); sys.exit(bool(bad))
