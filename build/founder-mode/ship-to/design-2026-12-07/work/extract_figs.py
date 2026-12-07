import re, json, html, os, sys
d = sys.argv[1]
canvas = json.load(open(os.path.join(d,'project/canvas.json')))
out=[]
for b in canvas['order']:
    t = open(os.path.join(d,'project',b),encoding='utf-8').read()
    figs = re.findall(r'<figure.*?</figure>', t, re.S)
    for i,f in enumerate(figs,1):
        badge = re.search(r'<span[^>]*>(.*?)</span>', f, re.S)
        img = re.search(r'src="/_blob/([0-9a-f]+)"', f)
        cap = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', f, re.S)
        out.append(dict(board=b, page=canvas['boards'][b]['page'], board_title=canvas['boards'][b]['title'], fig=i,
            badge=html.unescape(badge.group(1)) if badge else None, blob=img.group(1) if img else None,
            caption=html.unescape(re.sub('<[^>]+>','',cap.group(1))) if cap else None))
json.dump(out, open(sys.argv[2],'w'), indent=1, ensure_ascii=False)
print(len(out), 'figures;', len({o['blob'] for o in out if o['blob']}), 'unique blobs;', sum(1 for o in out if not o['blob']),'no-img')
from collections import Counter
print(Counter(o['page'] for o in out))
print(Counter(o['badge'] for o in out))
