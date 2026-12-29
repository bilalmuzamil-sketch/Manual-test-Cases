import sys; sys.path.insert(0,'../../testing-tools')
from tms_client import TMS
t=TMS(log_path='ops-write.jsonl'); un=lambda r:r.get('data',r); o=un(t.call('GET','/runs/90')[1])['description']; open('run-description-before.html','w').write(o)
for a,b in [('requirements version 45 of 29 Dec 2026, technical plan version 12','requirements version 46 of 29 Dec 2026, technical plan version 13'),('<p>44 tests are on hold','<p>47 tests are on hold')]:
    assert o.count(a)==1,(a,o.count(a)); o=o.replace(a,b)
print(t.call('PATCH','/runs/90',{'description':o})[0], un(t.call('GET','/runs/90')[1])['description']==o)
