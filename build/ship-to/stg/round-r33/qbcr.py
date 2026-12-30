# qbcr.py — the reading jobs for the cheques and the credit memos of the "stores the Ship To on its credit memos" tests. Usage: qbcr.py ca|us (from round-r30)
import json,sys
S='/home/user/Manual-test-Cases/build/ship-to/stg/';D=json.load(open(S+'qb-prepared-staging.json'));C=json.load(open(S+'qb-credits-staging.json'));us=sys.argv[1]=='us'
c='10007834' if us else '10005765';print(f"{c}|{D[c]['credit']}|{'Check' if us else 'Cheque'}|{D[c]['customer']}")
for c in (('10007839','10007906') if us else ('10007838','10007905')):
    for k,v in C[c].items(): print(f"{c}{k if len(C[c])>1 else ''}|{v['credit']}|Credit Memo|{D[c]['customer']}")
c='10007906' if us else '10007905';print(f"{c}|{C[c]['a']['credit']}|{'Check' if us else 'Cheque'}|{D[c]['customer']}")
