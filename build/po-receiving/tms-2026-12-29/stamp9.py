import sys; sys.path.insert(0,'../../testing-tools')
from tms_client import TMS
t=TMS(log_path='ops-attach.jsonl')
print(t.update_section(10000234,description='<p>Test cases are current as of 12/29/2026. Before you start testing, check whether the PRD, design or any other source has changed since then; if it has, update the test cases first.</p>')[0])
d='<p>Created 21 Dec 2026 on the QA lead&#039;s order, brought up to date on 29 Dec 2026. Holds the PO and Receiving test cases that a manual tester can run (PRD version 146 of 20 Dec 2026 with its comments up to 28 Dec 2026, the PRD Review page, the question page with answers up to question 156, the design, the tech plan and the tickets). Left out: 36 checks that only a developer or an API tool can do (folder &#34;Developer or automated checks&#34;). 29 tests in the run can&#039;t be run until SV-14295 is built: 26 are in the folder &#34;On hold - waiting for SV-14295&#34; and 3 are in &#34;To be Run On Staging&#34;; &#34;AUTOMATION: HOLD&#34; at their end says so.</p>'
print(t.call('PATCH','/runs/99',{'description':d})[0]); r=t.call('GET','/runs/99')[1]; r=r.get('data',r); print(r['description'][:200],r['name'],r['counts'])
