import sys; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:").replace('time.time()-T<150','time.time()-T<240'))
MS=['Sell him 2 wiper blades, no install']*3+['Sell him a set of wiper blades, no install','Parts only: 2 wiper blades','Sell him an alternator, parts only']
ks=[f'rw_15269_{i}' for i in range(6)]; mk(ks,{'make':'Freightliner','model':'Cascadia','year':'2019'})
from concurrent.futures import as_completed
with TP(5) as x:
    for f in as_completed([x.submit(run,z) for z in [[k,m] for k,m in zip(ks,MS)]]): open('/tmp/coach/rr/six.txt','a').write(f.result()+'\n')
open('/tmp/coach/rr/six.txt','a').write('DONE\n')
