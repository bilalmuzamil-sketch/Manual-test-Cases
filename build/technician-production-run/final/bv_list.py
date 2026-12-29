#!/usr/bin/env python3
"""bv_list.py [file] — the lists of tests in the build verification hand-over (facts only): parts 1 to 6 as ids -> final/bv.json"""
import re, json, subprocess, os
H = os.path.dirname(os.path.abspath(__file__))
t = subprocess.run(['git', 'show', 'origin/claude/build-verification-setup-aieu36:build/technician-production-bv/HANDOVER-2026-12-29.md'], capture_output=True, text=True, cwd=H).stdout
t = t.split('**Record every run')[0]; out = {}
for m in re.finditer(r'^(\d)\. \*\*(.*?)\*\*(.*)$', t, re.M):
    s = m[3]; s = re.split(r'(?<=\d)\. ', s)[0] if m[1] in '1235' and m[1] != '1' else s; ids = []
    for a, b in re.findall(r'C(\d{8})(?: to C(\d{8}))?', s): ids += range(int(a), int(b or a) + 1)
    out[m[1]] = [str(i) for i in dict.fromkeys(ids)]
json.dump(out, open(H + '/bv.json', 'w')); al = [i for v in out.values() for i in v]
print({k: len(v) for k, v in out.items()}, len(al), len(set(al)))
