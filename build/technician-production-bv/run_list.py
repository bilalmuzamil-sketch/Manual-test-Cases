"""The hand-over lists for run 90, checked live: every test READY, on its newest version, with the result it is listed under. Reads only."""
import sys,re; sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS
from concurrent.futures import ThreadPoolExecutor as P
t=TMS(); I={x['case_id']:x for x in t.get_all('/runs/90/items',{})}
with P(8) as p: C=dict(zip(I,p.map(t.case,I)))
def ex(s): return [i for a,b in re.findall(r'C(\d{8})(?: to C(\d{8}))?',s) for i in range(int(a),int(b or a)+1) if i in C]
def sh(L):
    L=sorted(L); r=[]; k=0
    while k<len(L):
        j=k
        while j+1<len(L) and L[j+1]==L[j]+1: j+=1
        r.append(f'C{L[k]}' if j==k else f'C{L[k]}, C{L[j]}' if j==k+1 else f'C{L[k]} to C{L[j]}'); k=j+1
    return ', '.join(r)
ready=lambda i:not C[i]['deleted_at'] and C[i]['expected'].rstrip().endswith('AUTOMATION: READY</p>') and I[i]['is_latest_version']
WAIT=set() # the tests of requirements version 46 stand in the folder 'On hold - waiting for the developer' and are not READY
AGAIN=ex('C10006320, C10006222, C10006233, C10006238 to C10006240, C10006247, C10006261, C10006262, C10006264, C10006266, C10006211, C10006212, C10006269, C10006270, C10006281, C10006282, C10006283, C10006289, C10006290, C10006298, C10006301 to C10006303, C10006310, C10006319, C10006325, C10006330, C10006336, C10006339, C10006343, C10006345, C10006346, C10006347, C10006350, C10006352 to C10006354, C10006359, C10006361, C10006363, C10006365, C10006366, C10006370, C10006372, C10006377, C10006378, C10006379, C10006381, C10006384, C10006385, C10006391, C10006395, C10006397, C10006402, C10006404, C10006408, C10006412, C10006415, C10006423, C10006425, C10006437, C10006452, C10006456, C10006468, C10008055, C10008057, C10008061, C10008076, C10008094, C10008147, C10008155, C10008163, C10006458, C10008169, C10008405')
TWO=ex('C10006230 C10008085 C10008089 C10008609 C10008623 C10008625 C10008627 C10008629 C10008848'); FAIL=ex('C10008394 C10008395')
FIRST=ex('C10006378')
st=lambda i:I[i]['current_status']; assert all(ready(i) and st(i)==1 for i in AGAIN),[i for i in AGAIN if not(ready(i) and st(i)==1)]; assert all(ready(i) for i in TWO+FAIL+FIRST+sorted(WAIT))
NEVER=[i for i in C if ready(i) and st(i)==3 and i not in WAIT]
S=lambda L:[i for i in L if i not in FIRST and i not in TWO]
allr=set(NEVER)|set(AGAIN)|set(TWO)|set(FAIL)|set(FIRST)
for n,L in (('FIRST',FIRST),('TWO',[i for i in TWO if i not in FIRST]),('NEVER',S(NEVER)),('FAIL',FAIL),('AGAIN',S(AGAIN)),('WAIT',WAIT)): print(n,len(L),sh(L))
print('TOTAL to run',len(allr),'ready',sum(ready(i) for i in C))
REST=[i for i in C if ready(i) and i not in allr]; import collections; print('REST',len(REST),sh(REST)); print('REST results now',dict(collections.Counter(st(i) for i in REST)),'(1 = passed)')
