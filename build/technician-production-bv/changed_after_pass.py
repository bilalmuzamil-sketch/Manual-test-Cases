"""Which passed tests of a run had their text changed after the pass? Reads only. usage: python3 changed_after_pass.py <run> <out.json>
Compares the version that was live when the newest result was written with today's text; the 'Last checked' line is left out."""
import sys,re,json,html,concurrent.futures as cf
sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS
t=TMS(); I=[x for x in t.get_all(f'/runs/{sys.argv[1]}/items',{}) if x.get('latest_result')]
n=lambda x:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x or ''))).strip()
cut=lambda x:re.sub(r'AUTOMATION: .*$','',re.sub(r'Last checked against build .*? on \d+/\d+/\d{4}\.','',n(x))).strip()
def one(x):
    i=x['case_id']; at=x['latest_result']['created_at']; V=t.call('GET',f'/cases/{i}/versions',{})[1]['data']
    old=[v for v in V if v['created_at']<=at]
    if not old: return i,['no version before the result']
    o=t.call('GET',f"/cases/{i}/versions/{max(v['version_no'] for v in old)}",{})
    if o[0]!=200: return i,['cannot read',str(o)[:120]]
    o=o[1].get('data',o[1]); c=t.case(i)
    return i,[f for f in('title','preconditions','steps','expected') if cut(o.get(f))!=cut(c.get(f))]
with cf.ThreadPoolExecutor(8) as e: R=dict(e.map(one,I))
json.dump(R,open(sys.argv[2],'w')); print(len(R),'with a result; changed after it:',sum(bool(v) for v in R.values()))
