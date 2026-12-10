"""10 Dec 2026 - QA lead answer 3: delete the 4 emptied feature folders only if their tests do not go orphan,
lose results, or get lost. Evidence (this session): deleting a folder leaves its run entries pointing at a folder
that no longer exists (484 such entries for live tests in older runs), and run 62 still lists 29 tests under these
four (5 of them, AccountingHub, hold results). So they are KEPT, with a plain note saying why. Description only."""
import sys, json, time
sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS()
LOG = open('apply/write-log-folders-2026-12-10.jsonl', 'a')
items = t.get_all('/runs/62/items')
for f in [10000040, 10000042, 10000044, 10000046]:
    s = t.ok('GET', '/sections/%d' % f)
    live = [c for c in t.get_all('/projects/1/cases', {'section_id': f}) if c.get('section_id') == f]
    n = sum(1 for i in items if i.get('section_id') == f)
    assert not live and s.get('description') is None, f
    d = ("Empty on purpose. Its tests were moved to the folders that say why they are on hold, blocked, or must run on "
         "staging after the release. This folder is kept because the Bill To run still lists %d of those tests under this "
         "folder name; deleting it would leave them in the run without a folder." % n)
    t.update_section(f, description=d)
    r = t.ok('GET', '/sections/%d' % f)
    ok = r.get('description') == d and r.get('name') == s.get('name')
    LOG.write(json.dumps({'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'op': 'update_section_description',
                          'section': f, 'run62_entries_under_it': n, 'readback_ok': ok}) + '\n')
    print(f, s.get('name'), n, 'OK' if ok else 'READBACK FAIL')
