"""eye.py — tonight's results with lines a person must look at: test, line, the picture, the expected words, and what was written when it was judged on 26 Dec. Usage: python3 eye.py main|solo|noengine|<ids…>"""
import glob,json,os,sys
S='/home/user/Manual-test-Cases/build/ship-to/';t0=float(open('/tmp/claude-0/shipto/r29.start').read());L=json.load(open(S+'stg/run-lists.json'));W=sum((L.get(a,[a]) for a in sys.argv[1:]),[]);b={}
for f in glob.glob('/tmp/claude-0/out/st-*/*/result.json'):
    if '/st-g91' in f or '/st-g92' in f: continue   # the control runs with one wrong letter on purpose
    m=os.path.getmtime(f)
    if m>t0:
        j=json.load(open(f))
        if j['id'] in W and (j['id'] not in b or m>b[j['id']][0]): b[j['id']]=(m,j,f)
J=json.load(open(S+'run70/judged-staging.json'));N=json.load(open(S+'run70/judged-r29.json')) if os.path.exists(S+'run70/judged-r29.json') else {}
for i in W:
    if i not in b: continue
    for l in b[i][1]['lines']:
        k=f"{l['step']}.{l.get('k')}"
        if l['st']!='ok' and k not in N.get(i,{}): print(i,k,l['st'],os.path.dirname(b[i][2])+f"/step-{l['step']}.png",'\n   EXP',l.get('was') or l['exp'],'\n   SEEN',l.get('seen'),'\n   26DEC',J.get(i,{}).get(k))
