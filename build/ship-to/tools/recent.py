# recent.py <minutes> [bad] — results of the last minutes, one line each; "bad" = only those not fully verified
import json,glob,os,time,sys
now=time.time(); n=float(sys.argv[1])*60; B=len(sys.argv)>2
for f in sorted(glob.glob('/tmp/claude-0/out/st-s*/*/result.json'),key=os.path.getmtime):
    m=os.path.getmtime(f)
    if now-m<n:
        j=json.load(open(f)); bad=[f"{l['step']}.{l['k']}:{l['st']}:{str(l.get('err') or l.get('got'))[:130]}" for l in j['lines'] if l['st']!='ok']
        if not bad and not j.get('stopped'):
            if not B: print(time.strftime('%H:%M',time.gmtime(m)),f.split('/')[4],j['id'],'ALLOK')
        elif not (B and f.split('/')[4].startswith('st-s18') and not any('fail' in b for b in bad) and not j.get('stopped')): print(time.strftime('%H:%M',time.gmtime(m)),f.split('/')[4],j['id'],bad,str(j.get('stopped') or '')[:230].replace('\n',' '))
