import json,re,html,sys,os
H=os.path.dirname(os.path.abspath(__file__)); C={c['id']:c for c in json.load(open(H+'/tms-live-2026-12-22.json'))}
def tx(h):
    h=re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',r'[img]',h or ''); h=re.sub(r'<li[^>]*>','\n- ',h); h=re.sub(r'<(br|/p|/div|/h\d)[^>]*>','\n',h); h=re.sub(r'<[^>]+>','',h)
    return re.sub(r'\n\s*\n+','\n',html.unescape(h)).strip()
if __name__=='__main__':
    for i in sys.argv[1:]:
        c=C[int(i)]; print('=====',i,c['title'],'| refs',c['refs'],'|',c['_path'],'| upd',c.get('updated_at'),c.get('updated_by'))
        for k in('preconditions','steps','expected'): print('--',k); print(tx(c.get(k)))
