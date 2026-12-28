import sys; k=[int(x) for x in sys.argv[1:]]; sys.argv=['x','[]']; exec(open('/tmp/coach/say.py').read().split("if __name__")[0])
for i in k:
    c,t=th(W[i]['id']); print('##',i,W[i]['n'],c)
    if c!=200: continue
    for m in sorted(msgs(t['thread']['id']),key=lambda m:m['created_at']): print('  ',('SC: ' if m['author_type']!='user' else 'ME: ')+re.sub(r'\s+',' ',str(m.get('text') or m.get('content')))[:450])
    for p in t['plans'][-1:]: print('  plan',p['status']); print('\n'.join(fmt(p)))
