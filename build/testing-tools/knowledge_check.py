#!/usr/bin/env python3
"""knowledge_check.py - is everything we learned still FINDABLE? Run at session start and after saving any lesson (Rule 117).
Exit 0 = healthy. 1. recall-selftest.tsv: each query must bring back its lesson. 2. playbook section names are unique.
3. every file / playbook § pointer in the books leads somewhere. 4. recent findings folders whose ticket no book mentions."""
import re,os,sys,glob,collections,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import recall as R
os.chdir(R.ROOT); bad=0; db=R.load()
print('1. Can each saved lesson be found?'); n=0
for l in open('build/testing-tools/recall-selftest.tsv'):
    if l.startswith('#') or '\t' not in l: continue
    q,exp=l.rstrip('\n').split('\t'); n+=1; res,_=R.search(q.split(),db)
    if not any(exp.lower() in (x[4]+' '+x[5]).lower() for k in ('lessons','playbook','rules') for x in res.get(k,[])[:8]): bad+=1; print(f'   NOT FOUND: "{q}" should bring back "{exp}"')
print(f'   {n} questions tried')
P='build/APP-ACTIONS-PLAYBOOK.md'; pb=open(P).read()
ID=r'([A-Z]{1,2}(?:\.\d+[a-z]*)?(?:-[A-Z0-9]+)?)'
heads=[m.group(1) for m in re.finditer(r'(?m)^#{2,4} (?:§ ?)?'+ID+r'(?![\w])(?!\.\d)(?![^\n]{0,4}addendum)(?=[\s.:])',pb) if not re.match(r'^[A-Z]{1,2}$',m.group(1)) or re.match(r'#+ (§|[A-Z]{1,2}\.)',m.group(0)+pb[m.end():m.end()+1])]
d=[k for k,v in collections.Counter(heads).items() if v>1]; bad+=len(d); print('2. Playbook sections sharing a name:',d or 'none')
dead=[]
for b in ['CLAUDE.md',P,'build/LESSONS-INDEX.md','build/JIRA-TICKET-STANDARD.md','build/PROCESS-CATALOG.md']:
    for i,l in enumerate(open(b),1):
        if 'none of which exist here' in l or 'LEARNINGS-LOG' in l or '`06-DEFECT' in l or 'blocker_gate' in l: continue
        for m in re.findall(r'(?<![\w/])((?:build|testrail-import)/[\w./-]+?\.(?:md|py|mjs|sh|json|csv|xlsx|docx))(?![\w])',l):
            if not os.path.exists(m): dead.append(f'{b}:{i} -> {m}')
        for m in re.findall(r'(?i:playbook)[^§\n]{0,14}§\s*'+ID,l):
            if m not in heads and not re.search(r'(?m)^#{1,5}.*(§\s*|\b)'+re.escape(m)+r'(?![\w])',pb): dead.append(f'{b}:{i} -> playbook §{m}')
bad+=len(dead); print('3. Pointers that lead nowhere:',len(dead) or 'none'); [print('  ',x) for x in dead[:20]]
books=pb+open('build/LESSONS-INDEX.md').read()+open('CLAUDE.md').read(); cut=(datetime.date.today()-datetime.timedelta(days=int(os.environ.get('DAYS','21')))).isoformat(); miss=[]
for f in sorted(glob.glob('build/*/')):
    m=re.search(r'(20\d\d-\d\d-\d\d)/$',f)
    if m and m.group(1)>=cut:
        t=re.findall(r'(?i)sv-?(\d{4,5})',f)
        if (t and not any('SV-'+x in books for x in t)) or (not t and os.path.basename(f[:-1]) not in books): miss.append(f)
print('4. Recent findings no book mentions (check: anything to promote?):',len(miss) or 'none'); [print('  ',x) for x in miss]
print('\nRESULT:', 'HEALTHY' if not bad else f'{bad} PROBLEM(S) - fix before starting work'); sys.exit(bool(bad))
