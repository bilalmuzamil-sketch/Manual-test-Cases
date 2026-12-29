# dup.sh word [word..] : tickets whose text has ALL words
python3 - "$@" <<'P'
import sys,re
w=[x.lower() for x in sys.argv[1:]]
for b in open('/tmp/coach/dup/all.txt').read().split('@@')[1:]:
    if all(re.search(x,b.lower()) for x in w):
        print(b.split('\n')[0][:170])
        for l in b.split('\n')[1:]:
            if re.search(w[0],l.lower()): print('     ',l.strip()[:230]); break
P
