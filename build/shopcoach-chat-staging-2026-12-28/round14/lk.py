import sys; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
print([k for k in W if k.startswith('dr_')])
for k in list(W):
    if k.startswith('dr_'):
        c,t=th(W[k]['id']); print(k,W[k]['n'],c,str(t)[:160] if c!=200 else (busy(t),[ (p['status'],len((p.get('proposal') or {}).get('lines') or [])) for p in t['plans']],(t.get('turn') or t.get('thread') or {}) and str(t.get('turn'))[:200]))
