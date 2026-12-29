# ask.py <batch.json>: {"key":["question",...]} on a chat that already has a plan
import json,sys; BF=sys.argv[1]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
B=json.load(open(BF))
with TP(8) as x:
    from concurrent.futures import as_completed
    for f in as_completed([x.submit(run,[k]+m) for k,m in B.items()]): print(f.result(),flush=True)
