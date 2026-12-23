# Fresh read-back of every Ship To test after the writes: markers, checked lines, who last changed it, run 70 on the newest version, nothing lost against the start copy. Usage: final_read.py <start bodies json> <out json>
import sys, os, json, re, html, collections
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bill-to-bv')); sys.path.insert(0, 'tms')
from tms_client import TMS
S = json.load(open(sys.argv[1])); 
with ThreadPoolExecutor(6) as p: N = dict(zip(S, p.map(lambda k: TMS().case(int(k)), S)))
json.dump(N, open(sys.argv[2], 'w')); t = TMS(); tx = lambda s: html.unescape(re.sub('<[^>]+>', ' ', s or ''))
mk = collections.Counter(re.sub(r'\d+/\d+/\d+', 'D', (re.findall(r'AUTOMATION: [^<]*', html.unescape(c['expected'])) or ['NONE'])[-1])[:95] for c in N.values()); [print(n, m) for m, n in mk.most_common()]
print('one marker each', all(len(re.findall('AUTOMATION: ', c['expected'])) == 1 for c in N.values()), '| checked line', sum('ecked against build v26.50.3' in c['expected'] for c in N.values()), '| last changed by', collections.Counter(c['updated_by'] for c in N.values()), '| automated', sum(c['automation_status'] == 3 for c in N.values()))
print('title/section moved', [k for k in N if N[k]['title'] != S[k]['title'] or N[k].get('section_id') != S[k].get('section_id')], '| step counts changed', [k for k in N if N[k]['steps'].count('<li>') != S[k]['steps'].count('<li>')])
strip = lambda h: re.sub(r'\s+', ' ', re.sub(r'(Last|Partly) checked against build.*$', '', re.sub(r'AUTOMATION:.*$', '', tx(h), flags=re.S), flags=re.S)).strip()
print('Expected wording changed', [k for k in N if strip(N[k]['expected']) != strip(S[k]['expected'])])
r = {i['case_id']: i for i in t.get_all('/runs/70/items')}; k0 = next(iter(r.values())); vk = [x for x in k0 if 'version' in x]; print('run entries', len(r), vk, 'behind', [c for c, i in r.items() if str(c) in N and i.get('case_version_no', i.get('version_no', N[str(c)]['version_no'])) != N[str(c)]['version_no']][:10], '| status', collections.Counter(i['current_status'] for i in r.values()))
