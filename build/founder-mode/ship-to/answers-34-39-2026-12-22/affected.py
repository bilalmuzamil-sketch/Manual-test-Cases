"""List live Ship To cases touching a rule PRD v34/v35 changed: by quote text removed, by rule number in refs, by keyword."""
import json,re,html
C=json.load(open('tms-live-2026-12-22.json'))
def pl(h):
    h=re.sub(r'<[^>]+>',' ',h or ''); return re.sub(r'\s+',' ',html.unescape(h)).strip()
rules={'S1-R7':0,'S1-R11':0,'S4-R2':0,'S5-N2':0,'S5-E3':0,'S5-E4':0,'S5-E5':0,'S8-R5':0,'S9-N2':0,'S9-E1':0,'S11-R9':0,'S11-N2':0,'S15-R2':0}
kw={'Edit Work Order':r'Edit Work Order','Cancel':r'"Cancel"|\bCancel\b','held':r'AUTOMATION: HOLD','wait':r'waits? for the save|still saving|while .{0,60}saving','reverse':r'\bReverse\b.*delete|delete.*tax.*[Rr]evers'}
for c in C:
    allt=' '.join(pl(c.get(k)) for k in('title','preconditions','steps','expected'))+' '+pl(json.dumps(c.get('steps_separated') or ''))
    refs=str(c.get('refs') or '')
    hr=[r for r in rules if re.search(r+r'\b',refs)]
    ht=[r for r in rules if r not in hr and re.search(r+r'\b',allt)]
    hk=[k for k,v in kw.items() if re.search(v,allt)]
    if hr or ht or hk: print(c['id'],'|',c['title'],'| refs',hr,'| text',ht,'|',hk)
