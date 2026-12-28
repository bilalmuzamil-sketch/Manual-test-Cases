"""Adds the group 4 sections (Ammar's cards 86 to 95) to CHANGE-LIST.md. Safe to run again."""
import json,re
C=[c for c in json.load(open('SIXTH-LIST.json'))['cases']]; s=open('CHANGE-LIST.md').read().split('\n## Changed because of cards 86 to 95')[0].rstrip()
u=[c for c in C if c['group']=='4' and c['action']=='update']; n=[c for c in C if c['group']=='4' and c['action']=='create']
Q={'q104':'Card 86: part number on a closed Internal or No Charge job','q105':'Card 87: editing a placed stock PO','q106':'Card 88: Avg Cost at or below zero stock','q107':'Card 89: who sees Receive on Purchase Orders','q108':'Card 90: part descriptions','q109':'Card 91: receiving on a phone','q110':'Card 92: deleting an ordered part from a part sale','q111':'Card 93: a PO left empty after a full credit','q112':'Card 94: an extra carrier invoice','q113':'Card 95: QuickBooks words on the vendor invoice page'}
s+='\n\n## Changed because of cards 86 to 95 (%d)\nAnswers saved on "Fast POs PRD Review" on 28 December 2026, 16:55 UTC.\n\n'%len(u)+'\n'.join('- [%s](https://tms.shopview.com/cases/%s): %s'%(c['title'],c['tms_id'],c['why']) for c in u)
s+='\n\n## New tests from cards 86 to 95 (%d)\n'%len(n)
for q,t in Q.items():
    x=[c['title'] for c in n if c['points'][0]==q]
    if x: s+='\n### %s (%d)\n'%(t,len(x))+'\n'.join('- '+i for i in x)+'\n'
open('CHANGE-LIST.md','w').write(s+'\n')
print(len(u),len(n)); 
import collections; print(collections.Counter(c['points'][0] for c in n)); [print(c['key'],c['tms_id'],c['title']) for c in u]
