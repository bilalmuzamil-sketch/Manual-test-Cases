import json,re,html,sys
B=["Customer, Bill To and Remit Payment To on invoices and estimates","Invoice email to the Bill To","Receivables follow the Bill To","Reverse and invoice again","Deleting a customer that pays for others","Work Order Log","Asset Work Orders tab - whole history and Customer filter","Customer portal","QuickBooks sync","AccountingHub","IBS and invoice export","API - Public API Bill To on work orders and invoices","Release day","What must not change"]
d=json.load(open('live-cases-2026-12-01.json'))
def txt(h):
    if not h: return ''
    h=re.sub(r'<li>','\n- ',h); h=re.sub(r'<br\s*/?>|</p>|<p>','\n',h)
    h=re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>',r'[IMG \1]',h)
    h=re.sub(r'<[^>]+>','',h); h=html.unescape(h)
    return re.sub(r'\n\s*\n+','\n',h).strip()
idx=[int(x) for x in sys.argv[1:]]
for i in idx:
    f=B[i]
    cs=[c for c in d if c['folder'].split(' > ')[-1]==f]
    print(f'\n######## FOLDER {i}: {f} ({len(cs)})')
    for c in cs:
        print(f"\n=== {c['id']} v{c['version_no']} cb{c['created_by']} ub{c['updated_by']} refs: {c['refs']}\nT: {c['title']}\nPRE:\n{txt(c['preconditions'])}\nSTEPS:\n{txt(c['steps'])}\nEXP:\n{txt(c['expected'])}")
        if c.get('steps_separated'): print('STEPS_SEP: '+json.dumps(c['steps_separated'])[:300])
        o=c.get('our_last_version')
        print('OURS: '+(o['title'] if o else 'NONE'))
