#!/usr/bin/env python3
"""Ship To (FM): sheet rows TP-76..TP-96 kept LOCALLY (no Google Sheet write, coordinator 22 Dec 2026). Replaces each draft name (TP22-Nn)
with the case created in TMS on 22 Dec (C-id and link), from ../tms-2026-12-22/write-state-2026-12-22.json, and writes
../TECH-PLAN-SHEET-ROWS-LOCAL.json: TP-01..TP-75 stay in their own files (listed), TP-76..TP-96 follow."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.dirname(H)
rows = json.load(open(H + '/TECH-PLAN-SHEET-ROWS-2026-12-22.json'))
cre = json.load(open(S + '/tms-2026-12-22/write-state-2026-12-22.json'))['created']
def sub(v):
    if isinstance(v, str):
        return re.sub(r'\bTP22-(N\d+)\b', lambda m: ('C%s (https://tms.shopview.com/cases/%s)' % (cre['TP22-' + m.group(1)], cre['TP22-' + m.group(1)])) if ('TP22-' + m.group(1)) in cre else m.group(0), v)
    if isinstance(v, list): return [sub(x) for x in v]
    if isinstance(v, dict): return {k: sub(x) for k, x in v.items()}
    return v
out = {'sheet': 'Ship To – PRD and tech plan differences and how each was settled (local rows; not written to a Google Sheet)',
       'earlier_rows': {'TP-01..TP-75': ['answers-2026-12-07/TECH-PLAN-SHEET-ROWS-2026-12-07.json', 'answers-2026-12-07/TECH-PLAN-SHEET-ROWS-mapped.json',
                                          'techplan-2026-12-09/sheet-findings-rows.json', 'techplan-2026-12-09/sheet-settled-rows.json'],
                        'Google Sheet (TP-01..TP-75 only)': 'https://docs.google.com/spreadsheets/d/1WnHk5jpYElQrgSE8TRWNx1V356cM0tCC3j0KkvX3o9M'},
       'added_2026-12-22': {'rows': 'TP-76..TP-96', 'source': 'techplan-2026-12-22/TECH-PLAN-SHEET-ROWS-2026-12-22.json (tech plan revisions 8-10)',
                            'summary': rows['summary'], 'rows_data': sub(rows['rows'])}}
left = sorted(set(re.findall(r'TP22-N\d+', json.dumps(out['added_2026-12-22']))))
out['added_2026-12-22']['drafts_not_in_tms'] = left
json.dump(out, open(S + '/TECH-PLAN-SHEET-ROWS-LOCAL.json', 'w'), indent=1, ensure_ascii=False)
print('rows', len(rows['rows']), [r['finding'] for r in rows['rows']][0], '..', [r['finding'] for r in rows['rows']][-1], '| drafts still unnamed:', left or 'none')
