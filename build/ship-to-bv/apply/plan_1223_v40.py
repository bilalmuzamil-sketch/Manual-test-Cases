# C10007907 and one sentence of C10005674 turned to S7-R10 v40 (Chris, question 52, answer a). RUN ONLY AFTER THE QA LEAD'S YES. Steps 1-8 unchanged; 9 and 10, title and marker change.
# What the new step 9 and 10 say was seen on screen twice on 23 Dec (questions/q52-evidence.txt).
import sys, os, json; D = sys.argv[1]; os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../../bill-to-bv'); sys.path.insert(0, 'tms'); from tms_client import TMS
k = TMS().case(10007907); assert k['created_by'] == 4 and k['automation_status'] != 3
def sub(s, a, b): assert s.count(a) == 1, (a, s.count(a)); return s.replace(a, b)
U = '&#34;ST-V38-6 Unit %s&#34;'
e = sub(k['expected'], f'Both {U%"A"} and {U%"B"} are listed: the two assets were not merged.', f'{U%"B"} is listed and {U%"A"} is not: the work order&#039;s asset was merged into the asset that already had the VIN.')
e = sub(e, 'The asset details show &#34;Ship To: ST-V38-6 Yard&#34;.', 'The asset details show &#34;Ship To: ST-V38-6 Yard&#34;: the asset had no Ship To, so it took the merged asset&#039;s.')
e = sub(e, 'AUTOMATION: HOLD - the app merges the two assets here, the requirements say it does not; released when Chris answers question 52 on the Ship To Questions page', 'AUTOMATION: READY')
s = sub(k['steps'], f'Click the row of {U%"A"}.', f'Click the row of {U%"B"}.')
q = TMS().case(10005674); assert q['created_by'] == 4 and q['automation_status'] != 3   # "only here" is no longer true in v40: drop the explanation, keep the check
q5 = sub(q['expected'], '&#34;Merge&#34; button either: two assets become one only when the VIN is changed here to one another asset already has.', '&#34;Merge&#34; button either.')
json.dump({10007907: {'expected': e, 'steps': s, 'title': "Completing a work order with another customer's VIN merges the two assets"}, 10005674: {'expected': q5}}, open(D + '/plan.json', 'w'))
json.dump({x['id']: {'base_version': x['version_no'], 'updated_by': x['updated_by']} for x in (k, q)}, open(D + '/plan-info.json', 'w')); print('plan ready', q5[-420:])
