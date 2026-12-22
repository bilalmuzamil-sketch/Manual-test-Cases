"""Shared helpers for the 22 Dec 2026 draft passes (coverage-gap fixes, Rule 156 PRD-validation answers, approved decisions).
Edits the worker file DRAFTS-W*-2026-12-21.json holding each key; merge_drafts.py then rebuilds ALL-DRAFTS and authoring/proposals.json,
so ALL-DRAFTS and the worker file stay identical. Drafts only: nothing here writes to TMS."""
import json, os, glob, copy
H = os.path.dirname(os.path.abspath(__file__)); SUITE = os.path.abspath(H + '/../..')
DR = SUITE + '/drafts'
TMS = json.load(open(SUITE + '/tms-2026-12-21/write-result-2026-12-21.json'))['cases']
PREFIX_W = {'S1': 'W1', 'S2': 'W1', 'S3': 'W2', 'S4': 'W2', 'S5': 'W2', 'S6': 'W3', 'S7': 'W3', 'S8': 'W3', 'S12': 'W3',
            'S9': 'W4', 'S10': 'W4', 'S11': 'W4', 'S13': 'W5', 'S14': 'W6', 'S15': 'W6', 'S16': 'W7', 'S17': 'W7', 'S18': 'W7',
            'S19': 'W7', 'INV': 'W8', 'D': 'W9'}

class Drafts:
    def __init__(self):
        self.files = {}
        for f in sorted(glob.glob(DR + '/DRAFTS-W*-2026-12-21.json')):
            self.files[os.path.basename(f)[7:9]] = (f, json.load(open(f)))
        self.log = []
    def _list(self, w):
        d = self.files[w][1]; return d if isinstance(d, list) else d['cases']
    def get(self, key):
        for w in self.files:
            for c in self._list(w):
                if c['key'] == key: return c
        raise KeyError(key)
    def all(self):
        for w in self.files:
            for c in self._list(w): yield c
    def mark_update(self, c):
        tid = TMS.get(c['key'])
        if tid: c['action'] = 'update'; c['tms_id'] = tid
    def add(self, c):
        p = c['key'].split('-')[1].rstrip('0123456789') if False else c['key'].split('-')[1]
        w = PREFIX_W[p]
        assert all(x['key'] != c['key'] for x in self.all()), ('duplicate', c['key'])
        full = {'key': c['key'], 'action': 'create', 'tms_id': None, 'folder_path': c['folder_path'], 'title': c['title'],
                'preconditions': c['preconditions'], 'steps': c['steps'], 'expected': c['expected'], 'automation': c['automation'],
                'refs': c['refs'], 'pictures': c.get('pictures', []), 'held': c.get('held', False), 'hold_reason': c.get('hold_reason'),
                'basis': c['basis'], 'no_manual': False}
        check(full)
        self._list(w).append(full); self.log.append({'key': c['key'], 'op': 'create', 'worker': w})
        return full
    def save(self):
        for w, (f, d) in self.files.items():
            json.dump(d, open(f, 'w'), indent=1, ensure_ascii=False)

def E(*blocks):
    return [{'step': i + 1, 'results': list(r)} for i, r in enumerate(blocks)]

def check(c):
    assert len(c['title']) <= 80 and ';' not in c['title'], (c['key'], len(c['title']))
    assert [b['step'] for b in c['expected']] == list(range(1, len(c['steps']) + 1)), (c['key'], len(c['steps']), [b['step'] for b in c['expected']])
    assert c['automation'].startswith('AUTOMATION: '), c['key']
    assert len(c['refs']) <= 250, c['key']
    if c['key'].startswith('PR-D-') and c['action'] == 'create': assert c['title'].startswith('Design: '), c['key']
    for p in c['pictures']: assert os.path.exists(os.path.join(SUITE, '../..', p)), (c['key'], p)
