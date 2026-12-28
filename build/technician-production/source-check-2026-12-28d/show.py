"""Plain text of a slice of MERGED.json for the reviewers: python3 show.py content|new|wording [from] [to]"""
import json,sys
M=json.load(open('MERGED.json')); k=sys.argv[1]; from fx import load
L=M['new'] if k=='new' else [v for v in M['edits'].values() if v['kind']==k]; a,b=(int(x) for x in (sys.argv[2:4] or (0,999)))
for d in L[a:b]:
    print(f"\n######## {d['key']} {d.get('id','NEW')} [{d.get('folder','')}] {d['title']}\nwhy: {d['why']} ({d['finding']}) refs: {d['refs']}")
    o=load(d['id']) if 'id' in d else None
    for x in d['pre']: print('  PRE'+('' if not o or x in o['pre'] else '*'),x)
    if o: [print('  PRE-removed',x) for x in o['pre'] if x not in d['pre']]
    for n,(s,e) in enumerate(zip(d['steps'],d['exp']),1): print(f"  {n}. {s}  =>  {' | '.join(e)}" + ('' if not o or (s in o['steps'] and e in o['exp']) else '   *CHANGED*'))
    if o: [print('  OLD step',s,'=>',' | '.join(e)) for s,e in zip(o['steps'],o['exp']) if s not in d['steps'] or e not in d['exp']]
    print('  END',d['tail'][-1])
