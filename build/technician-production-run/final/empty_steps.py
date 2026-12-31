#!/usr/bin/env python3
"""empty_steps.py <round> — steps at which the report had NO row (server too slow, error line, or a test that wants it empty): these pictures are looked at before posting, because a note of an earlier round would hide it (31 Dec 2026, 10006444)."""
import json,glob,os,time,sys
R='/tmp/claude-0/tp/final/'+sys.argv[1]; b={}
for f in glob.glob(R+'/out/*/*/result.json'):
    try: j=json.load(open(f))
    except Exception: continue
    if j['id'] not in b or os.path.getmtime(f)>b[j['id']][0]: b[j['id']]=(os.path.getmtime(f),j,os.path.dirname(f))
for i,(m,j,d) in sorted(b.items(),key=lambda x:x[1][0]):
    g=j.get('grids',{}); e=[n for n,x in g.items() if not x.get('rows')]
    if e:
        t=[time.strftime('%H:%M:%S',time.gmtime(os.path.getmtime(f'{d}/step-{n}.png'))) for n in e if os.path.exists(f'{d}/step-{n}.png')]
        print(i,j['title'][:60],'| empty at steps',','.join(e),'of',len(g),t[:1],t[-1:], 'STOPPED' if j.get('stopped') else '')
