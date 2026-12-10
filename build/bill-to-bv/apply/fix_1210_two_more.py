"""10 Dec 2026 - (1) C10005314: the due maintenance service's "Create work order" was seen on qb1 (probe q29: service row menu on our own
asset TEST-SV-12289 BV UNIT; pressing it made a work order) -> its 'Partly checked' line becomes 'Last checked ... 12/10/2026'.
(2) C10005385: the role line named only what the user must NOT have; it now names the role the same way C10005480 does.
Expected wording untouched. Ours only. Fenced by tms_results_guard (Rule 125)."""
import sys, json, datetime
sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS(); log = open('apply/write-log-stamp-2026-12-10.jsonl', 'a'); done = []
c = t.case(10005314); assert c['created_by'] == 4
OLD = '<p>Partly checked against build v26.48.3-eb29626 (QA site qb1) on 12/9/2026; not yet seen on that build: a due maintenance service and the way a work order is made from it.</p>'
assert c['expected'].count(OLD) == 1; new = c['expected'].replace(OLD, '<p>Last checked against build v26.48.3-eb29626 (QA site qb1) on 12/10/2026.</p>')
t.update_case(10005314, {'expected': new}); r = t.case(10005314); ok = r['expected'] == new and r['steps'] == c['steps'] and r['preconditions'] == c['preconditions']
print(10005314, c['version_no'], '->', r['version_no'], ok); done += [10005314] if ok else []
log.write(json.dumps({'ts': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'op': 'update_case', 'case': 10005314, 'field': 'expected (last-checked line only)', 'readback_ok': ok}) + '\n')
c = t.case(10005385); assert c['created_by'] == 4
OLD = "signed in as a user without &#039;View and Manage AP/AR Data&#039;, at the test location."
NEW = ("signed in as a user whose role has &#039;Work orders → Create &amp; Edit&#039; and &#039;Customers → View&#039; but not "
       "&#039;View and Manage AP/AR Data&#039; (if no such role exists, create one for this test), at the test location.")
assert c['preconditions'].count(OLD) == 1; newp = c['preconditions'].replace(OLD, NEW)
t.update_case(10005385, {'preconditions': newp}); r = t.case(10005385); ok = r['preconditions'] == newp and r['expected'] == c['expected'] and r['steps'] == c['steps']
print(10005385, c['version_no'], '->', r['version_no'], ok); done += [10005385] if ok else []
log.write(json.dumps({'ts': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'op': 'update_case', 'case': 10005385, 'field': 'preconditions (role line only)', 'readback_ok': ok}) + '\n')
res = t.call('POST', '/runs/62/items/update-version', {'case_ids': done}); print('update-version:', res)
