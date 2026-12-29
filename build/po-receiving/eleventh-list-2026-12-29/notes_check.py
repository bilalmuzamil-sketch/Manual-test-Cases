"""Rule 165: is the note of every PO answer in our saved records? Prints the answers whose saved note text differs from the page. Usage: notes_check.py <db_list dump> ..."""
import json,re,subprocess,os,sys
W=lambda s:re.findall(r'[a-z0-9]+',re.sub(r'\\+u[0-9a-f]{4}',' ',s).lower())
G=lambda w:{tuple(w[i:i+6]) for i in range(len(w)-5)}
fs=[f for f in subprocess.run(['git','ls-files','-z','--','.'],capture_output=True,text=True).stdout.split('\0') if re.search(r'\.(json|md|txt)$',f) and re.search(r'nswer|ANSWER|REVIEW|review|LEDGER|uestion|QUESTION|COMMENT',f) and os.path.getsize(f)<6e6]
sh={f:G(W(open(f,errors='ignore').read())) for f in fs}
for d in sys.argv[1:]:
    R=[json.loads(l) for l in open(d) if l.startswith('{')]; out=[]
    for r in R:
        g=G(W(r['data'].get('note') or r['data'].get('notes') or ''))
        if g:
            b=max((len(g&s)/len(g),p) for p,s in sh.items())
            if b[0]<.9: out.append((round(b[0],2),r['id'],r['updatedAt'][:16],b[1]))
    print(os.path.basename(d),len(R),'answers; saved note under 90% the same:',len(out)); [print('  ',o) for o in sorted(out)]
