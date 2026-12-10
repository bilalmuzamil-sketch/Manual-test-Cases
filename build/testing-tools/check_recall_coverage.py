#!/usr/bin/env python3
"""check_recall_coverage.py — 10 Dec 2026 (QA lead: "there should not be a single learning/rule/playbook/skill/discovery you have written ...
not retrievable for you in the future"): every committed note or script under build/ (.md .py .mjs .mts .sh .ts, < 3 MB, not ARCHIVE,
not node_modules) must be in recall.py's index. Exit 1 and the first unindexed paths if not. Run by selftest_workspace.py.
Usage: python3 build/testing-tools/check_recall_coverage.py"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
src = open(os.path.join(HERE, 'recall.py')).read().split("if __name__")[0]
g = {'__file__': os.path.join(HERE, 'recall.py'), '__name__': 'recall_cov'}; exec(compile(src, 'recall.py', 'exec'), g)
idx = {os.path.realpath(p) for k, p in g['files'](None)}
ls = subprocess.run(['git', '-C', ROOT, 'ls-files', 'build'], capture_output=True, text=True).stdout.split('\n')
miss = [f for f in ls if f.endswith(('.md', '.py', '.mjs', '.mts', '.sh', '.ts')) and 'ARCHIVE' not in f and '/node_modules/' not in f and not f.endswith('testing-tools/recall.py')
        and os.path.isfile(os.path.join(ROOT, f)) and os.path.getsize(os.path.join(ROOT, f)) < 3_000_000 and os.path.realpath(os.path.join(ROOT, f)) not in idx]
print(f'{len(idx)} files indexed, {len(miss)} committed notes/scripts NOT searchable'); [print('  MISSING', m) for m in miss[:20]]
sys.exit(1 if miss else 0)
