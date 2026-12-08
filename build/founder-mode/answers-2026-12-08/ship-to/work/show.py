import sys
t=open(sys.argv[1]).read().split('\n=== ')
ids=set(sys.argv[2].split(','))
for b in t:
    b=b.lstrip('= ')
    if b.split(' ')[0] in ids: print('=== '+b); print()
