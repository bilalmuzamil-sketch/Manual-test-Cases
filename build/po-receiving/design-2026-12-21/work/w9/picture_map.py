import json,re,os,collections
B='/home/user/Manual-test-Cases/build/po-receiving/design-2026-12-21'
caps={}
for line in open(B+'/work/captions.md'):
    m=re.match(r'^(\d{1,2}\.\d{1,2}[a-z]?) (.*)',line.strip())
    if m: caps[m.group(1)]=caps.get(m.group(1),'')+' '+m.group(2)
M=collections.defaultdict(set)
for f in sorted(os.listdir(B+'/shots')):
    m=re.match(r'flow(\d+)-\d+-(\d+[a-z]?)-',f)
    if not m: continue
    b=f"{m.group(1)}.{m.group(2)}"
    ids=set(re.findall(r'\bS\d{1,2}-[RNE]\d+\b',caps.get(b,'')))|{x.upper().replace(' ','-') for x in re.findall(r'\bs\d{1,2} r\d+\b',f.replace('-',' '))}
    for i in ids: M[i].add('build/po-receiving/design-2026-12-21/shots/'+f)
for c in json.load(open('/home/user/Manual-test-Cases/build/po-receiving/drafts/DRAFTS-W9-2026-12-21.json'))['cases']:
    for b in c['basis']:
        for p in c['pictures']: M[b].add(p)
C=json.load(open(B+'/work/w9/prd-corpus.json'))
valid={k:v for k,v in M.items() if k in C}
out={"made":"2026-12-21","by":"W9 design worker",
     "how":"PRD requirement id -> design pictures a tester should compare with: ids cited in each board's caption (work/captions.md, read in full) and in the picture's file name, plus the pictures attached to the W9 Design cases for that id. Paths are relative to the repository root.",
     "ids_mapped":len(valid),"prd_ids_total":len(C),
     "not_mapped_note":"Ids with no picture are behaviour the boards do not cite by id or do not draw; story workers' cases follow the PRD for those. Ids cited by captions but absent from PRD v146: "+", ".join(sorted(k for k in M if k not in C)),
     "map":{k:sorted(v) for k,v in sorted(valid.items(), key=lambda kv:(int(re.match(r'S(\d+)',kv[0]).group(1)),kv[0]))}}
json.dump(out,open(B+'/PICTURE-MAP.json','w'),indent=1)
print('mapped',len(valid),'of',len(C))
