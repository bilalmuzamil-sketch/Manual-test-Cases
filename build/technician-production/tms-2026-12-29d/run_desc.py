import sys; sys.path.insert(0,'../../testing-tools')
from tms_client import TMS
t=TMS(log_path='ops-write.jsonl'); g=lambda:(lambda r:r.get('data',r))(t.call('GET','/runs/90')[1]); o=g()['description']; open('run-description-before.html','w').write(o)
a='9 tests are on hold: 7 wait for the change for reopened lines (S4-E5c), 1 for the long dash of a fixed-price line, 1 for a record that cannot be made on the screens. 39 tests are run after the report is on staging; use'
b='10 tests are on hold, in the folder "On hold - waiting for the developer": 7 wait for the change for reopened lines (S4-E5c), 1 for the long dash of a fixed-price line, 2 for the fix of SV-15130 (C10008394 and C10008395). 35 tests are run after the report is on staging; use'
c='<p>C10008394 and C10008395 fail until SV-15130 is fixed. The Skipped tests are retired.</p>'
e='C10006255, C10006269, C10006303 and C10006326 use'
assert o.count(a)==1 and o.count(c)==1 and o.count(e)==1
n=o.replace(a,b).replace(c,'<p>The Skipped tests are retired.</p>').replace(e,'C10006255, C10006269, C10006303, C10006326 and C10008596 use')
print(t.call('PATCH','/runs/90',{'description':n})[0], 'same after read', g()['description'][:1200])
