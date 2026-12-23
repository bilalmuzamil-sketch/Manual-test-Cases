import sys,json,re,html
C={c['id']:c for c in json.load(open('/tmp/claude-0/s/009377708766/scratchpad/live-v37.json'))['cases']}
p=lambda h:re.sub(r'\n\s*\n+','\n',html.unescape(re.sub('<[^>]+>','\n',h or ''))).strip()
for i in map(int,sys.argv[1:]):
    c=C[i]; print('=====',i,'v%s sec %s'%(c['version_no'],c['section_id']),c['title'],'| auto',c.get('automation_status'),'by',c['created_by'],'upd',c['updated_at'][:16])
    print('PRE:',p(c['preconditions'])); print('STEPS:',p(c['steps'])); print('EXP:',p(c['expected']))
