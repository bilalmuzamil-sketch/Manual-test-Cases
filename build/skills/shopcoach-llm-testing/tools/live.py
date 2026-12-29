import sys; k=sys.argv[1]; sys.argv=['qs.py','st','[]']; import re; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
x=th(W[k]['id'])[1]; print(W[k]['n'],'busy',busy(x))
for m in msgs(x['thread']['id']): print('-',re.sub(r'\s+',' ',str(m.get('text') or m.get('content')))[:270])
