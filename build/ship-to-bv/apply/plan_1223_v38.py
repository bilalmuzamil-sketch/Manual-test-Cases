# Requirements v38 (QA lead: "Yes to all three", 23 Dec 2026): C10007903 turned to the new S7-R10 and Ready; C10007895 last step's reason (S4-R3); C10005890 marker = retired.
import sys, os, re, json; D = sys.argv[1]; os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../../bill-to-bv'); sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS(); P = {}; I = {}
def one(c, subs, **more):
    k = t.case(c); assert k['created_by'] == 4 and k['automation_status'] != 3; e = k['expected']
    for a, b in subs: assert e.count(a) == 1, (c, a, e.count(a)); e = e.replace(a, b)
    P[c] = dict(expected=e, **more); I[c] = {'base_version': k['version_no'], 'updated_by': k['updated_by']}
HOLD = "<p>AUTOMATION: HOLD - waiting for the product owner&#039;s answer to Ship To question 51 (do two assets merge while completing a work order)</p>"
one(10007903, [
  ('<li>The two assets become one asset.</li>', '<li>The work order moves to &#34;ST-V37-15 Unit B&#34;.</li>'),
  ('<li>The asset details show &#34;Ship To: ST-V37-15 Yard&#34;: it had no Ship To, so it took the other asset&#039;s.</li>',
   '<li>The Assets tab still lists both &#34;ST-V37-15 Unit A&#34; and &#34;ST-V37-15 Unit B&#34;: the two assets are not merged.</li><li>The asset details of &#34;ST-V37-15 Unit B&#34; still show no Ship To.</li>'),
  (HOLD, '<p>AUTOMATION: READY</p>')], title="Completing a work order with another asset's VIN does not merge the two assets")
one(10007895, [('The gray line is hidden again: it is hidden while the pre-selected tax is selected.', 'The gray line is hidden again: it names the tax that is picked now.')])
one(10005890, [(HOLD, '<p>AUTOMATION: HOLD - retired on 12/23/2026 (QA lead): two assets no longer merge while completing a work order, so C10007903 checks this</p>')])
json.dump(P, open(D + '/plan.json', 'w')); json.dump(I, open(D + '/plan-info.json', 'w')); print(len(P))
