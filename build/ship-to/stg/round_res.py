import glob,json,os,sys
t0=float(open('/tmp/claude-0/shipto/r29.start').read())
for i in sys.argv[1:]:
    fs=sorted([f for f in glob.glob('/tmp/claude-0/out/st-*/*/result.json') if f'-{i}-' in f and os.path.getmtime(f)>t0 and '/st-g91' not in f and '/st-g92' not in f],key=os.path.getmtime)
    for f in fs:
        j=json.load(open(f)); print('==',i,f.split('/')[4],{k:v for k,v in j.items() if k in('stopped','error','stop')}, [ (l['step'],l.get('k'),l['st']) for l in j['lines']])
    if fs: 
        for l in j['lines']: print('  ',l['step'],l['st'],'|',str(l.get('was') or l.get('exp'))[:200],'|',str(l.get('seen'))[:300])
