"""Summary of the two Accounting folders inside the Bill To tree plus the text matches (ah/ah-cases.json)."""
import sys, json, re
sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS(); hits = {o['id']: o for o in json.load(open('ah/ah-cases.json'))}
for sid in (10000042, 10000193):
    cs = t.cases(1, section_id=sid); print('FOLDER', sid, 'cases', len(cs))
    for c in cs: hits.setdefault(c['id'], {'id': c['id'], 'title': c['title'], 'by': c.get('created_by'), 'why': 'folder %d' % sid})
rows = []
for cid, o in sorted(hits.items()):
    c = t.case(cid); m = re.findall(r'AUTOMATION:[^<\n]{0,120}', c.get('expected') or '')
    rows.append({**o, 'section': c.get('section_id'), 'by': c.get('created_by'), 'marker': m[-1] if m else None, 'auto': c.get('automation_status') or c.get('is_automated')})
    print(cid, '| by', c.get('created_by'), '| sec', c.get('section_id'), '|', (c.get('title') or '')[:90], '|', (m[-1] if m else '-')[:90])
json.dump(rows, open('ah/ah-scope.json', 'w'), indent=1); print('TOTAL', len(rows))
