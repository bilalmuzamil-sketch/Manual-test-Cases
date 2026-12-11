"""q22_build.py — 11 Dec 2026 (QA lead Q22 "You have my permission" + standing order: every test passed on anyone's answer must pass for a NEW tester
from the test alone). For the reverse-first group: swap the PRD v29 S6-N1 quote (its last sentence was removed in v31) for the v31 text, drop the now
redundant Chris Q36 quote, relabel v29→v31 only after EVERY quoted requirement sentence is found verbatim in v31, re-stamp. Writes q22/<item>.spec.json."""
import json, subprocess, re, html, sys
T = open('/tmp/tms/token').read().strip(); V31 = open('/tmp/claude-0/prd-billto-v31.md').read()
items = {i['id']: i for i in json.load(open('../items.json'))}
OLD = "An invoiced document has no Change Customer, as today; staff reverse the invoice first. An issued invoice never changes: it keeps its Bill To. Invoicing again after Reverse bills the work order&#039;s Bill To. A self-billed document stays self-billed, so invoicing again after Reverse bills the new customer, as today."
NEW = "An invoiced document has no Change Customer, as today; staff reverse the invoice first. An issued invoice never changes: it keeps its Bill To. Invoicing again after Reverse bills the work order&#039;s Bill To. After Reverse, Change Customer follows S6-R1 as on any open document."
Q36 = re.compile(r" Chris Ward, Bill To question sheet, question 36, 10 Dec 2026: &#34;No, as today\. An invoiced work order has no Change Customer button; staff reverse the invoice first\.&#34;")
REW = re.compile(r"<p>Reworded on 12/10/2026 to the reverse-first route \(QA lead decision, 10 Dec 2026: follow Chris Ward's answer to question 36\)\.</p>")
STAMP = re.compile(r"Last checked against build [^<]* on \d+/\d+/\d{4}\.")
out = {}
for it in map(int, sys.argv[1:]):
    cid = items[it]['case_id']; d = json.loads(subprocess.run(['curl', '-s', '-H', f'Authorization: Bearer {T}', f'https://tms.shopview.com/api/v1/cases/{cid}'], capture_output=True, text=True).stdout); d = d.get('data', d)
    if str(d.get('created_by')) in ('1', '2') or d.get('automation_status') == 3: out[it] = 'SKIP (Vladimir/Automated)'; continue
    e = d['expected']; n0 = e.count(OLD); e = e.replace(OLD, NEW); e = Q36.sub('', e); e = REW.sub('', e); e = e.replace(" (QA lead decision, 10 Dec 2026: follow Chris Ward&#039;s answer to question 36)", ", as Bill To PRD v31 S6-N1 describes")
    quotes = re.findall(r'(S\d+-[A-Z]?\d+[a-z]?|M\d+): &#34;(.*?)&#34;', e); bad = [q for q in quotes if html.unescape(q[1]).replace('’', "'") not in V31.replace('’', "'")]
    if bad: out[it] = {'NOT IN v31': [b[0] + ': ' + html.unescape(b[1])[:90] for b in bad]}; continue
    e = e.replace('Bill To PRD v29 (Confluence page 1003585538)', 'Bill To PRD v31 (Confluence page 1003585538, 11 Dec 2026)'); e = STAMP.sub('Last checked against build v26.48.3-8cd0422 (QA site qb1) on 12/11/2026.', e)
    json.dump({'set_expected': e}, open(f'q22/{it}.spec.json', 'w'), indent=1); out[it] = {'cid': cid, 'oldQuote': n0, 'quotes': len(quotes)}
print(json.dumps(out, indent=1))
