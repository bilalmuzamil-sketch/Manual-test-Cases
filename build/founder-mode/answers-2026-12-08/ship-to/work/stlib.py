import json
def st_library():
    base='ship-to/'
    keyof={}
    for f in ['tms-2026-12-07/write-result-2026-12-07.json','answers-2026-12-07/write-result-2026-12-07.json','answers2-2026-12-07/write-result-2026-12-07.json']:
        for k,i in json.load(open(base+f))['created']: keyof[i]=k
    drafts={}
    for f in ['tms-2026-12-07/FINAL-DRAFTS.json','answers-2026-12-07/DRAFTS-2026-12-07.json','answers2-2026-12-07/DRAFTS.json']:
        for x in json.load(open(base+f)): drafts[x['key']]=x
    return keyof,drafts
