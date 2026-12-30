import sys,json; sys.path.insert(0,'../../testing-tools'); from tms_client import TMS
t=TMS(log_path='ops-write.jsonl'); un=lambda r:r.get('data',r); ST='../tms-2026-12-14/state.json'; st=json.load(open(ST))
def kids(L=None):
    for s in (t.tree(1) if L is None else L):
        if s['id']==10000216: return s['children']
        r=kids(s.get('children') or [])
        if r is not None: return r
h=[s for s in kids() if s['id']==10000267]
if h:
    assert not h[0].get('children') and not t.get_all('/projects/1/cases',{'section_id':10000267}),'not empty'
    c,d=t.delete_section(10000267); print('delete folder',c,d if c>=300 else ''); assert c<300
    st['folders'].pop('HOLD',None); json.dump(st,open(ST,'w'),indent=1)
c,d=t.call('POST','/sections/10000269/move',{'parent_id':10000216,'position':0}); t.log('move_section',10000269,c); print('order',c,d if c>=300 else '')
o=un(t.call('GET','/runs/90')[1])['description']; open('run-description-before.html','w').write(o)
a='47 tests are on hold, in the folder &#34;On hold - waiting for the developer&#34;: they test the on/off switches, the limit of 4,000 work orders and the block on deleting a technician who has finished work, which are not on the test site yet. '
assert o.count(a)==1; n=o.replace(a,'Some tests in the folder &#34;Story 0&#34; need a switch turned on or off while the test runs: ask the developer (Nikola Mitrovic). ')
print('description',t.call('PATCH','/runs/90',{'description':n})[0], un(t.call('GET','/runs/90')[1])['description']==n)
print([(s['id'],s['name']) for s in kids()])
