"""10 Dec 2026 - QA lead: "IBS is enabled on staging, you need to find the customers having it in their profile."
Read on staging 12/10/2026: Settings -> IBS still not set up (not connected), yet 240 customers carry an IBS number
on their profile, and our own 9 Dec before-release PDF of S2-43582 printed "(IBS#: 1228904)" with no connection.
So the 'blocked until IBS is connected' precondition and marker are factually wrong. This changes ONLY:
precondition bullet 2 (the connection claim), bullet 3 (names the concrete new number 1228905, unused on staging),
and the marker line -> the standard release-day hold. Steps and the expected wording are untouched (57/114).
Ours (created_by 4). Fenced by tms_results_guard.py snapshot/compare (Rule 125)."""
import sys, json, datetime
sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS(); CID = 10000857
c = t.case(CID); assert c['created_by'] == 4 and c['automation_status'] != 3
OLD2 = ('<li>The organization is connected to IBS. On 12/9/2026 staging was NOT connected to IBS (Settings → IBS was not set up), '
        'so this test is blocked until it is.</li>')
NEW2 = ('<li>Staging does not need to be connected to IBS for this test: the number printed after &#34;IBS#:&#34; comes from the '
        'customer&#39;s &#34;IBS&#34; field. On 12/10/2026 staging was still not connected to IBS (Settings → IBS not set up), '
        'and the before-release PDF below still printed the number.</li>')
OLD3 = 'You need a second IBS account number to switch it to (below: the new number).'
NEW3 = 'Switch it to 1228905 (below: the new number); no other staging customer uses 1228905 (checked 12/10/2026).'
OLDM = ('AUTOMATION: HOLD - blocked: staging is not connected to IBS (Settings → IBS is not set up), so the IBS number cannot be '
        'checked there; before values are taken; run on staging after Bill To arrives and IBS is connected')
NEWM = 'AUTOMATION: HOLD - needs the before values taken on staging before Bill To reaches staging; run on staging after it arrives'
pre = c['preconditions'].replace('&#039;', '&#39;') if OLD2 not in c['preconditions'] else c['preconditions']
pre0 = c['preconditions']
assert pre0.count(OLD2) == 1, 'bullet 2 not found verbatim'; assert pre0.count(OLD3) == 1, 'bullet 3 not found'
assert c['expected'].count(OLDM) == 1, 'marker not found'
newpre = pre0.replace(OLD2, NEW2).replace(OLD3, NEW3); newexp = c['expected'].replace(OLDM, NEWM)
v0 = c['version_no']; t.update_case(CID, {'preconditions': newpre, 'expected': newexp}); r = t.case(CID)
ok = (r['steps'] == c['steps'] and r['title'] == c['title'] and r['expected'].replace(NEWM, OLDM) == c['expected']
      and 'IBS#' in r['preconditions'] and '1228905' in r['preconditions'] and 'blocked until' not in r['preconditions'])
print(CID, v0, '->', r['version_no'], 'OK' if ok else 'READBACK FAIL')
res = t.call('POST', '/runs/62/items/update-version', {'case_ids': [CID]}) if ok else None
print('update-version:', json.dumps(res)[:200])
open('staging-before/write-log-ibs-2026-12-10.jsonl', 'a').write(json.dumps({'ts': datetime.datetime.utcnow().isoformat() + 'Z',
    'op': 'update_case', 'case': CID, 'fields': ['preconditions', 'expected(marker only)'], 'version_before': v0,
    'version_after': r['version_no'], 'readback_ok': ok, 'run62_update_version': str(res)[:200]}) + '\n')
