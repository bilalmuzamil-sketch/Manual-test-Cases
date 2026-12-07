# First-pass classification of the text inventory (every row gets a class and a reason). Leftovers are classified in MANUAL.
import json, re, sys, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
inv = json.load(open(os.path.join(B, 'work/inv-raw.json')))
mine = json.load(open(os.path.join(B, '../DRAFTS-DESIGN-2026-12-07.json')))
lib = json.load(open(os.path.join(B, '../DRAFTS-LIBRARY-2026-12-07.json')))
def txt(c): return ' '.join([c['title']] + c['preconditions'] + c['steps'] + [r for e in c['expected'] for r in e['results']]).lower().replace('’', "'")
MT = {c['key']: txt(c) for c in mine}; LT = {c['key']: txt(c) for c in lib}
DATA_WORDS = ['west channel', 'abbey', 'abbott', 'bear creek', 'harvest trail', 'county line', 'rockland', 'prairie rose', 'oak harbor', 'east ridge',
  'old trail', 'staging', 'lethbridge', 'accokeek', 'melanie', 'bryan', 'cassandra', 'christopher', 'kathryn', 'david collier', 'cody johnson', 'admin shopview',
  'kelowna', 'penticton', 'calgary', 'vernon', 'vancouver', 'summerland', 'spokane', 'fort mcmurray', 'fort smith', 'smithmouth', 'bowmanborough', 'iqaluit',
  'lakeshore', 'kirschner', 'dartmouth', 'macaw', 'fisher street', 'industrial way', 'water street', 'franklin', 'mcdougal', 'spall road', 'trent', 'anderson way',
  'freightliner', 'ford', 'sany', 'john deer', 'repellendus', 'lorem', 'sequi', 'marine construction', 'boat launch', 'drop ship location', 'parts receiving',
  'calgary gravel', 'gate 3', 'apt.', 'suite', 'fuel', 'coolant', 'quality control', 'thermostat', 'water pump', 'brake', 'fan clutch', 'deliver and install',
  'empty bays', 'build lines', 'shopcoach', 'e.g.', 'jenniferburgh', 'south justin', 'nunavut', 'alberta', 'british columbia', 'washington', 'quebec']
BADGES = ['After: this build', 'Production (v26.48.0)', 'New, no before exists', 'After: Bill To only', 'After: Bill To and Ship To']
def where_file(w): return w.split(':')[0].split('/')[-1]
out = []
for r in inv['rows']:
    t = r['text']; tl = t.lower().replace('’', "'"); f = where_file(r['where']); cls = None; why = ''
    mk = [k for k, v in MT.items() if tl in v]; lk = [k for k, v in LT.items() if tl in v]
    if f == 'SKILL.md':
        cls, why = 'OUT-OF-SCOPE', "design tool's own authoring guide (no ShopView or Ship To text; brief: tool files are out of scope after the check)"
    elif any(t.startswith(b) for b in BADGES):
        cls, why = 'OUT-OF-SCOPE', 'designer badge on a figure (before/after marker), not app text'
    elif mk:
        cls, why = 'COVERED', ', '.join(mk[:4]) + (' +%d' % (len(mk) - 4) if len(mk) > 4 else '')
    elif lk:
        cls, why = 'COVERED', 'library ' + ', '.join(lk[:3]) + (' +%d' % (len(lk) - 3) if len(lk) > 3 else '')
    elif re.search(r'\$\d|\d{3}|\bS2-|\bP2-|INV-|CM-|EST-|\(\d', t) or any(w in tl for w in DATA_WORDS):
        cls, why = 'DATA', 'sample record data on a screenshot or caption (names, addresses, numbers, amounts)'
    out.append(dict(r, **{'class': cls or '', 'reason': why}))
json.dump(out, open(os.path.join(B, 'work/inv-pass1.json'), 'w'), indent=1, ensure_ascii=False)
left = [o for o in out if not o['class']]
print('rows', len(out), 'left', len(left))
for o in left: print(repr(o['text'])[:160], '|', where_file(o['where']))
