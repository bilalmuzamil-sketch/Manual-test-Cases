import json,sys,difflib
for k in sys.argv[1:]:
    try: S=json.load(open(f'/tmp/coach/rc-staging-{k}.json')); P=json.load(open(f'/tmp/coach/rc-prod-{k}.json'))
    except Exception as e: print(k,'missing',e); continue
    print('###',k)
    for n in dict.fromkeys(list(S)+list(P)):
        a,b=S.get(n,'(none)'),P.get(n,'(none)')
        if n in('noteText','audit','lineMenu','topMenu','nav'): print(' ',n,'SAME' if a==b else f'\n     S {a[:420]}\n     P {b[:420]}')
        else:
            A,B=set(a.split()),set(b.split()); print(' ',n,'SAME' if A==B else f'S only {sorted(A-B)} | P only {sorted(B-A)}')
