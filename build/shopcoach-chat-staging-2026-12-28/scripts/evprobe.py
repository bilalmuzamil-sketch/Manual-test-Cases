import sys; sys.argv=['x','[]']; exec(open('/tmp/coach/say.py').read().split("if __name__")[0])
c,r=api('POST','/api/shopcoach/events',{}); print('EVENTS',c,str(r)[:200])
