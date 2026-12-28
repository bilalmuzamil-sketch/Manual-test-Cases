# pics.py — 28 Dec 2026: annotated pictures for the "passed on Staging" comments of the fixed Ship To tickets. pics.json: {"<ticket>-<n>": {"src": "<test>/<step>" | path, "crop": [x,y,w,h], "title": "…", "marks": [[x,y,w,h,"good","text"]]}} in raw pixels. Usage: /usr/bin/python3 pics.py [name …] → /tmp/claude-0/shipto/tkp/<name>.png
import json,os,subprocess,sys
sys.path.insert(0,'/home/user/Manual-test-Cases/build/ship-to/run70/staging-comments'); from raw import raw
from PIL import Image
D='/tmp/claude-0/shipto/tkp/';os.makedirs(D,exist_ok=True);P=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/pics.json'))
for n,p in P.items():
    if sys.argv[1:] and not any(n.startswith(a) for a in sys.argv[1:]): continue
    i=Image.open(raw(p['src'])).convert('RGB');c=p.get('crop') or [0,0,i.width,i.height];c[2]=min(c[2],i.width-c[0]);c[3]=min(c[3],i.height-c[1]);i.crop((c[0],c[1],c[0]+c[2],c[1]+c[3])).save(D+'src.png');out=D+n+'.png'
    if os.path.exists(out): os.remove(out)
    r=subprocess.run(['/usr/bin/python3','/home/user/Manual-test-Cases/build/testing-tools/annotate_v2.py',D+'src.png',out,'--title',p['title'],'--scale','2']+[a for m in p['marks'] for a in ('--mark',f"{m[0]-c[0]},{m[1]-c[1]},{m[2]},{m[3]}:{m[4]}:{m[5]}")],capture_output=True,text=True)
    print(n,Image.open(out).size if os.path.exists(out) else r.stderr[-300:])
