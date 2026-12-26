#!/usr/bin/env python3
"""genuine_gate.py — refuse to file a Jira defect (or put one to the QA lead) until every known cause of an "Obsolete" ticket is ruled out.

Why (QA lead, 10 Dec 2026): "make sure that the defects you file should be real defects and not your mistakes ... create a strategy around
them to protect repeating the same mistakes ... such mistakes can cost me my Job." 163 of our tickets since 1 Aug 2026 ended OBSOLETE; the 78
with a stated reason fall into eleven causes C1–C11 (build/obsolete-review-2026-12-10/README.md); C12 is Rule 178 (a fault in a test already passed on the QA branch). Each cause is one check below. Rule 140's six
checks and Rule 143's comparison gate are folded in; finding_gate.py (instrument) and comparison_gate.py (two sides) are run when their files exist.

Usage:  python3 genuine_gate.py --check <folder>      reads <folder>/GENUINE.json; exit 0 = may file, 1 = refused (every reason printed)
        python3 genuine_gate.py --template <folder>   writes an empty GENUINE.json to fill in
        python3 genuine_gate.py --selftest            proves it refuses each cause and accepts a complete form
"""
import json, os, subprocess, sys, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = {
  "claim": "one plain sentence: what the product does wrong",
  "title": "the ticket title you would use",
  "C1_own_setup": {"state_made_through_screen": None, "settings_checked": [{"setting": "", "value": "", "why_it_could_cause_this": ""}],
                    "what_would_make_this_my_fault": "", "how_ruled_out": "", "finding_gate": "path to finding evidence json, or 'n/a: why'"},
  "C2_production": {"observed_on": "YYYY-MM-DD", "result": "differs | same | not_on_production", "evidence": "screenshots / note",
                     "not_on_production_reason": "only for a brand-new feature: why production cannot show it"},
  "C3_already_decided": {"source": {"document": "", "version": "", "section": "", "read_on": "YYYY-MM-DD", "quote": ""},
                          "whole_section_notes_and_comments_read": None, "slack_search": "what was searched, where, result",
                          "jira_search": "JQL + result", "newest_po_statements": "quote the newest PO/designer word on this topic, or 'none found'",
                          "decided_already": None},
  "C4_app_standard": {"compared_screens": ["screen 1 and what it does", "screen 2 and what it does"], "build_matches_app_standard": None,
                       "only_styling_differs": None},
  "C5_reproduced": {"times": 0, "build": "", "last_reproduced_at": "ISO time (UTC)", "evidence": ""},
  "C6_duplicate": {"jql": "", "results_read": 0, "duplicate_of": None},
  "C7_ticket_shape": {"issuetype": "Story Defect", "parent": "SV-", "priority": "Medium", "other_type_reason": ""},
  "C8_not_a_test_gap": {"is_product_fault": None, "explain": "why this is the product misbehaving, not missing test data or route"},
  "C9_user_reachable": {"through_screen": None, "evidence": ""},
  "C11_feature_in_build": {"in_build": None, "evidence": "commit / build marker / code line showing the feature is in the build tested"},
  "C12_passed_on_qa_before": {"passed_before": None, "which_result": "test number, date and build of my Passed result, or how I know there is none", "why_not_caught": "what its pictures show: overlooked / could not show there (why) / the test did not ask / changed since (what)",
                              "checked_again_how": "fresh records, control, requirement read again", "reported_to_him": "when and where", "his_yes": "his words, only for a fault in a test I had passed before (Rule 178)"},
}
def need_text(x, n=15): return isinstance(x, str) and len(x.strip()) >= n and 'YYYY' not in x
def check(folder):
  f = os.path.join(folder, 'GENUINE.json'); R = []
  if not os.path.exists(f): return [f'no {f}']
  try: g = json.load(open(f))
  except Exception as e: return [f'GENUINE.json unreadable: {e}']
  if not need_text(g.get('claim', ''), 20) or 'plain sentence' in g.get('claim', ''): R.append('claim missing')
  c = g.get('C1_own_setup') or {}
  if c.get('state_made_through_screen') is not True: R.append('C1: the state was not re-made through the screen (records made behind the screen caused SV-14079)')
  st = [s for s in (c.get('settings_checked') or []) if need_text(s.get('setting', ''), 3) and need_text(s.get('value', ''), 1)]
  if not st: R.append('C1: no setting/data that could cause this was listed with its value (legacy layout, filters, location, zone, role...)')
  if not need_text(c.get('what_would_make_this_my_fault', ''), 20) or not need_text(c.get('how_ruled_out', ''), 20): R.append('C1: "what would make this my fault" and how it was ruled out are not written')
  fg = c.get('finding_gate', '')
  if isinstance(fg, str) and fg.startswith('n/a'):
    if len(fg) < 12: R.append('C1: finding_gate n/a without a reason')
  elif fg:
    p = fg if os.path.isabs(fg) else os.path.join(folder, fg); r = subprocess.run([sys.executable, os.path.join(HERE, 'finding_gate.py'), '--check', p], capture_output=True, text=True)
    if r.returncode: R.append('C1: finding_gate.py refused: ' + (r.stdout + r.stderr).strip()[-300:])
  else: R.append('C1: finding_gate not run and no n/a reason')
  c = g.get('C2_production') or {}; res = c.get('result'); REG = g.get('kind') == 'regular_bug'
  if REG:  # QA lead 10 Dec 2026: a fault that is not Bill To's is filed as a regular Bug — steps and pictures from Staging or production ONLY, never a QA site
    if res not in ('reproduced_on_production', 'reproduced_on_staging'): R.append('C2 (regular bug): result must be reproduced_on_production or reproduced_on_staging')
    if not need_text(c.get('evidence', ''), 15) or 'qa.shopview.com' in c.get('evidence', ''): R.append('C2 (regular bug): evidence must come from Staging/production, not a QA site')
    try:
      if (dt.date.today() - dt.date.fromisoformat(c.get('observed_on', ''))).days > 1: R.append('C2: not reproduced on Staging/production today/yesterday')
    except Exception: R.append('C2: observed_on is not a date')
  elif res == 'same': R.append('C2: production does the same — existing behaviour, NOT a defect of this work (Rules 121/146; SV-12853, SV-13897)')
  elif res == 'differs':
    if not need_text(c.get('evidence', ''), 15): R.append('C2: production evidence missing')
    try:
      if (dt.date.today() - dt.date.fromisoformat(c.get('observed_on', ''))).days > 1: R.append('C2: production not seen today/yesterday (Rule 143: seen that day)')
    except Exception: R.append('C2: observed_on is not a date')
    if os.path.exists(os.path.join(folder, 'COMPARISON.json')):
      r = subprocess.run([sys.executable, os.path.join(HERE, 'comparison_gate.py'), '--check', folder], capture_output=True, text=True)
      if r.returncode: R.append('C2: comparison_gate.py refused: ' + (r.stdout + r.stderr).strip()[-300:])
  elif res == 'not_on_production':
    if not need_text(c.get('not_on_production_reason', ''), 25): R.append('C2: "not on production" needs the reason production cannot show it')
  else: R.append('C2: production result must be differs / same / not_on_production')
  c = g.get('C3_already_decided') or {}; s = c.get('source') or {}
  for k in ('document', 'version', 'section', 'quote'):
    if not need_text(str(s.get(k, '')), 1 if k == 'version' else 3): R.append(f'C3: source {k} missing (quote the LIVE source, Rule 114/137)')
  try:
    if (dt.date.today() - dt.date.fromisoformat(s.get('read_on', ''))).days > 2: R.append('C3: the source was not read in the last 2 days — re-read the newest version')
  except Exception: R.append('C3: source read_on is not a date')
  if c.get('whole_section_notes_and_comments_read') is not True: R.append('C3: the whole section, its notes and comments were not read (SV-10340: a PRD comment explained it)')
  for k in ('slack_search', 'jira_search', 'newest_po_statements'):
    if not need_text(c.get(k, ''), 8): R.append(f'C3: {k} not done (SV-12546 was decided in Slack; SV-12208 in another ticket)')
  if c.get('decided_already') is not False: R.append('C3: decided_already must be false — if a PO/designer already ruled it, it is not a defect')
  c = g.get('C4_app_standard') or {}
  if len([x for x in (c.get('compared_screens') or []) if need_text(x, 10) and 'screen 1' not in x and 'screen 2' not in x]) < 2: R.append('C4: compare with two other screens of the app')
  if c.get('build_matches_app_standard') is not False:
    if c.get('build_matches_app_standard') is True and c.get('only_styling_differs') is True: R.append('C4: the build follows the app standard and only styling differs — a PO question, never a ticket (SV-11396, SV-13860, SV-13839)')
    elif c.get('build_matches_app_standard') is None: R.append('C4: build_matches_app_standard not answered')
  c = g.get('C5_reproduced') or {}
  if (c.get('times') or 0) < 2: R.append('C5: reproduce it at least twice')
  if not need_text(c.get('build', ''), 5): R.append('C5: build not recorded')
  try:
    t = dt.datetime.fromisoformat(c.get('last_reproduced_at', '').replace('Z', '+00:00'))
    if (dt.datetime.now(dt.timezone.utc) - t).total_seconds() > 6 * 3600: R.append('C5: last reproduced more than 6 hours ago — reproduce again right before filing (SV-11868, SV-11229)')
  except Exception: R.append('C5: last_reproduced_at is not an ISO time')
  c = g.get('C6_duplicate') or {}
  if not need_text(c.get('jql', ''), 10): R.append('C6: duplicate search (JQL) not done')
  if c.get('duplicate_of'): R.append(f"C6: duplicate of {c['duplicate_of']} — comment there instead")
  c = g.get('C7_ticket_shape') or {}
  if REG:
    if c.get('issuetype') != 'Bug': R.append('C7 (regular bug): issue type must be Bug')
  elif c.get('issuetype') != 'Story Defect' and not need_text(c.get('other_type_reason', ''), 15): R.append('C7: issue type must be Story Defect (or say why not) — SV-9993…SV-10000 were re-filed')
  if not REG and (not str(c.get('parent', '')).startswith('SV-') or len(str(c.get('parent', ''))) < 5): R.append('C7: owning story missing')
  if c.get('priority') != 'Medium': R.append('C7: priority must be Medium')
  c = g.get('C8_not_a_test_gap') or {}
  if c.get('is_product_fault') is not True or not need_text(c.get('explain', ''), 20) or 'why this is' in c.get('explain', ''): R.append('C8: a test-data/route gap is never a defect (SV-13896..13898) — explain why this is the product')
  c = g.get('C9_user_reachable') or {}
  if c.get('through_screen') is not True or not need_text(c.get('evidence', ''), 10): R.append('C9: show it happening through the screen (SV-11276 needed a direct request)')
  c = g.get('C11_feature_in_build') or {}
  if c.get('in_build') is not True or not need_text(c.get('evidence', ''), 15) or 'commit / build marker' in c.get('evidence', ''): R.append('C11: prove the build tested contains the feature (portal build without the Bill To stories)')
  c = g.get('C12_passed_on_qa_before') or {}   # Rule 178 (QA lead 26 Dec 2026)
  if c.get('passed_before') not in (True, False) or not need_text(c.get('which_result', ''), 8) or 'test number, date' in c.get('which_result', ''): R.append('C12: say whether this test was already passed on the QA branch, and which result (Rule 178)')
  elif c['passed_before']:
    for k, t in (('why_not_caught', 'why it was not caught there (open that result\'s pictures)'), ('checked_again_how', 'how it was checked again that it is real'), ('reported_to_him', 'when this was reported to the QA lead'), ('his_yes', 'his permission in his own words')):
      if not need_text(c.get(k, ''), 3 if k == 'his_yes' else 12) or 'what its pictures show' in c.get(k, '') or 'only for a fault' in c.get(k, ''): R.append(f'C12: missing {t} (Rule 178)')
  return R
def selftest():
  import tempfile, copy
  now = dt.datetime.now(dt.timezone.utc).isoformat(); today = dt.date.today().isoformat()
  good = {"claim": "The invoice prints the work customer's name in the Bill To block instead of the payer's name.", "title": "Bill To – x",
    "C1_own_setup": {"state_made_through_screen": True, "settings_checked": [{"setting": "Invoice layout", "value": "Modern", "why_it_could_cause_this": "legacy prints differently"}],
      "what_would_make_this_my_fault": "a record made behind the screen or the legacy layout switch", "how_ruled_out": "made through the screen, layout read on Settings", "finding_gate": "n/a: no reading instrument, the printed PDF is read"},
    "C2_production": {"observed_on": today, "result": "not_on_production", "evidence": "", "not_on_production_reason": "Bill To does not exist on production yet; new feature"},
    "C3_already_decided": {"source": {"document": "Bill To PRD", "version": "28", "section": "S5-R2", "read_on": today, "quote": "The Bill To block names the payer."},
      "whole_section_notes_and_comments_read": True, "slack_search": "Bill To channel 'Bill To block' — nothing", "jira_search": "text ~ 'Bill To block' — none", "newest_po_statements": "none found", "decided_already": False},
    "C4_app_standard": {"compared_screens": ["Estimate PDF prints the payer correctly", "Statement prints the payer correctly"], "build_matches_app_standard": False, "only_styling_differs": False},
    "C5_reproduced": {"times": 2, "build": "v26.48.3-eb29626", "last_reproduced_at": now, "evidence": "Screenshots 3 and 7"},
    "C6_duplicate": {"jql": "project = SV AND text ~ 'Bill To block' AND created >= -30d", "results_read": 3, "duplicate_of": None},
    "C7_ticket_shape": {"issuetype": "Story Defect", "parent": "SV-12310", "priority": "Medium"},
    "C8_not_a_test_gap": {"is_product_fault": True, "explain": "a user sees the wrong name on a printed invoice"},
    "C9_user_reachable": {"through_screen": True, "evidence": "Print button on the Finance tab"},
    "C11_feature_in_build": {"in_build": True, "evidence": "build eb29626 contains the Bill To print code (BillToBlock.vue)"},
    "C12_passed_on_qa_before": {"passed_before": True, "which_result": "10005301, 5 Dec 2026", "why_not_caught": "the old picture shows a customer without a payer, so it could not show", "checked_again_how": "two new records and a control without a payer", "reported_to_him": "chat 10 Dec 2026", "his_yes": "yes file it"}}
  bad = {"C1 behind screen": ("C1_own_setup", "state_made_through_screen", False), "C2 same": ("C2_production", "result", "same"),
         "C3 decided": ("C3_already_decided", "decided_already", True), "C4 standard": ("C4_app_standard", "build_matches_app_standard", True),
         "C5 once": ("C5_reproduced", "times", 1), "C6 dup": ("C6_duplicate", "duplicate_of", "SV-1"), "C7 task": ("C7_ticket_shape", "issuetype", "Task"),
         "C8 gap": ("C8_not_a_test_gap", "is_product_fault", False), "C9 api": ("C9_user_reachable", "through_screen", False), "C11 not in build": ("C11_feature_in_build", "in_build", False), "C12 no yes": ("C12_passed_on_qa_before", "his_yes", ""), "C12 no reason": ("C12_passed_on_qa_before", "why_not_caught", ""), "C12 not said": ("C12_passed_on_qa_before", "passed_before", None)}
  ok = True
  with tempfile.TemporaryDirectory() as d:
    json.dump(good, open(os.path.join(d, 'GENUINE.json'), 'w')); r = check(d)
    print('good form ->', 'ACCEPTED' if not r else 'REFUSED ' + '; '.join(r)); ok &= not r
    for name, (sec, k, v) in bad.items():
      b = copy.deepcopy(good); b[sec][k] = v
      if name == 'C4 standard': b[sec]['only_styling_differs'] = True
      json.dump(b, open(os.path.join(d, 'GENUINE.json'), 'w')); r = check(d); print(f'{name:18} ->', 'REFUSED' if r else 'ACCEPTED (WRONG)'); ok &= bool(r)
    b = copy.deepcopy(good); b['C5_reproduced']['last_reproduced_at'] = '2026-01-01T00:00:00+00:00'; json.dump(b, open(os.path.join(d, 'GENUINE.json'), 'w')); r = check(d); print('C5 stale          ->', 'REFUSED' if r else 'ACCEPTED (WRONG)'); ok &= bool(r)
    rb = copy.deepcopy(good); rb['kind'] = 'regular_bug'; rb['C2_production'] = {'observed_on': today, 'result': 'reproduced_on_production', 'evidence': 'app.shopview.com report at 1440 px, Screenshot 1'}; rb['C7_ticket_shape'] = {'issuetype': 'Bug', 'priority': 'Medium'}
    json.dump(rb, open(os.path.join(d, 'GENUINE.json'), 'w')); r = check(d); print('regular bug ok    ->', 'ACCEPTED' if not r else 'REFUSED ' + '; '.join(r)); ok &= not r
    rb['C2_production']['evidence'] = 'qb1.qa.shopview.com picture'; json.dump(rb, open(os.path.join(d, 'GENUINE.json'), 'w')); r = check(d); print('regular bug QA    ->', 'REFUSED' if r else 'ACCEPTED (WRONG)'); ok &= bool(r)
  print('SELFTEST', 'PASS' if ok else 'FAIL'); return 0 if ok else 1
if __name__ == '__main__':
  a = sys.argv[1:]
  if a[:1] == ['--selftest']: sys.exit(selftest())
  if len(a) == 2 and a[0] == '--template':
    os.makedirs(a[1], exist_ok=True); p = os.path.join(a[1], 'GENUINE.json')
    if os.path.exists(p): print('exists, not overwritten:', p); sys.exit(1)
    json.dump(TEMPLATE, open(p, 'w'), indent=1); print('wrote', p); sys.exit(0)
  if len(a) == 2 and a[0] == '--check':
    r = check(a[1])
    if r: print('REFUSED — do not file, do not ask. Fix or drop the finding:'); [print(' -', x) for x in r]; sys.exit(1)
    print('GENUINE GATE PASSED — the finding may be filed (Rule 62/113 still decide WHEN).'); sys.exit(0)
  print(__doc__); sys.exit(2)
