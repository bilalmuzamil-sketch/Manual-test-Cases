import sys; sys.path.insert(0,'../../testing-tools')
from tms_client import TMS
t=TMS(log_path='ops-write.jsonl'); un=lambda r:r.get('data',r); o=un(t.call('GET','/runs/90')[1])['description']; open('run-description-before.html','w').write(o)
R=[('the requirements version 44 of 28 Dec 2026, technical plan version 11','the requirements version 45 of 29 Dec 2026, technical plan version 12'),
('10 tests are on hold, in the folder &#34;On hold - waiting for the developer&#34;: 7 wait for the change for reopened lines (S4-E5c), 1 for the long dash of a fixed-price line, 2 for the fix of SV-15130 (C10008394 and C10008395). 35 tests are run after','44 tests are on hold, in the folder &#34;On hold - waiting for the developer&#34;: they test the on/off switches, the limit of 4,000 work orders and the block on deleting a technician who has finished work, which are not on the test site yet. 40 tests are run after'),
('<p>The Skipped tests are retired.</p>','<p>The report and the My Timesheets summary card are off for every shop until ShopView turns them on. Unless a test says otherwise, both must be on for the shop you test in. On the test site they stay on for Iron Ridge. On staging, ask the developers.</p><p>The Skipped tests and the tests shown as deleted are retired.</p>'),
('C10006303, C10006326 and C10008596 use records','C10006303, C10006326, C10008596 and the tests about a &#34;Deleted technician&#34; row use records')]
for a,b in R:
    assert o.count(a)==1,(a,o.count(a)); o=o.replace(a,b)
print(t.call('PATCH','/runs/90',{'description':o})[0], un(t.call('GET','/runs/90')[1])['description']==o)
h='Do not run these yet. They wait for something from the developer (Nikola Mitrovic). Now: the on/off switches for the report and the My Timesheets card, the limit of 4,000 work orders, and the block on deleting a technician who has finished work. When these are on the test site, the tests go to their story folders (the switch tests to a new folder, Story 0).'
print(t.update_section(10000267,description=h)[0])
root=un(t.call('GET','/sections/10000216')[1])['description']; add=' The report and the My Timesheets summary card are off for every shop until ShopView turns them on: unless a test says otherwise, both must be on for the shop you test in.'
if add not in root: print(t.update_section(10000216,description=root+add)[0])
s=un(t.call('GET','/sections/10000216')[1]); print(s['description'])
