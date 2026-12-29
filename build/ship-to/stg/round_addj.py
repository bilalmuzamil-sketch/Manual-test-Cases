import json,fcntl,sys,os
S=json.load(open('judged-staging.json')); ids=sys.argv[1:]
with open('judged-r29.json.lock','w') as lk:
    fcntl.flock(lk,fcntl.LOCK_EX); J=json.load(open('judged-r29.json')); J.update({i:S[i] for i in ids}); json.dump(J,open('judged-r29.json.tmp','w'),indent=1,ensure_ascii=False); os.replace('judged-r29.json.tmp','judged-r29.json')
