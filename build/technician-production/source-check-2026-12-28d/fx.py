"""Sales by Technician: live test <-> plain lists, so a draft starts from the LIVE wording and keeps the live HTML shape (28 Dec 2026)."""
import json,re,html,os
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H)
LIVE={c['id']:c for c in json.load(open(P+'/full-check-2026-12-28/live-cases.json'))}
_o=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tms-2026-12-28d/changed-by-other-session.json')
BASE=os.environ.get('FX_BASE')
if os.path.exists(_o) and not BASE: LIVE.update({int(k):v for k,v in json.load(open(_o)).items()})
KEY={v:k for k,v in json.load(open(P+'/tms-2026-12-14/state.json'))['cases'].items()}
un=lambda s:html.unescape(s)
def esc(s): return html.escape(s,quote=False).replace("'",'&#039;').replace('"','&#34;').replace('+','&#43;')
def load(cid):
    c=LIVE[cid]; pre=c['preconditions'] or ''; m=re.match(r'<ul>(.*?)</ul>(.*)$',pre,re.S)
    li=lambda s:[un(x) for x in re.findall(r'<li>(.*?)</li>',s,re.S)]
    d=dict(id=cid,key=KEY.get(cid),title=un(c['title']),refs=c['refs'],pre=li(m[1]) if m else [],pics=m[2] if m else pre,steps=li(c['steps'] or ''))
    e=c['expected'] or ''; b=re.findall(r'<p><strong>Step (\d+):</strong></p><ul>(.*?)</ul>',e,re.S); d['exp']=[li(x) for _,x in b]
    end=e.rfind('</ul>'); d['tail']=[un(x) for x in re.findall(r'<p>(.*?)</p>',e[end+5:],re.S)] if b else [e]
    return d
def dump(d):
    ul=lambda L:'<ul>'+''.join(f'<li>{esc(x)}</li>' for x in L)+'</ul>'
    return dict(title=d['title'],refs=d['refs'],preconditions=ul(d['pre'])+d['pics'],steps='<ol>'+''.join(f'<li>{esc(x)}</li>' for x in d['steps'])+'</ol>',
     expected=''.join(f'<p><strong>Step {i}:</strong></p>'+ul(r) for i,r in enumerate(d['exp'],1))+''.join(f'<p>{esc(x)}</p>' for x in d['tail']))
if __name__=='__main__':
    n=lambda s:un(s or ''); bad=[]
    for i,c in LIVE.items():
        o=dump(load(i)); f=[k for k in('title','preconditions','steps','expected') if n(o[k])!=n(c[k])]
        if f: bad.append((i,KEY.get(i),f))
    print(len(LIVE),'live tests; not a clean round trip:',bad)
