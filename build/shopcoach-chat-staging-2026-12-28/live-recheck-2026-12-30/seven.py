import sys; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:").replace('time.time()-T<150','time.time()-T<240'))
MS=['Sell him 4 lug nuts, no install','Sell him 3 marker lights, no install','4 mudflaps, parts only, no labor','Just the parts for front brakes, customer does the work','Parts only: 2 batteries and a terminal kit','Customer just wants to buy 2 headlight bulbs, he will put them in himself']
ks=[f'rx_15269_{i}' for i in range(6)]; mk(ks,{'make':'Freightliner','model':'Cascadia','year':'2019'})
from concurrent.futures import as_completed
with TP(5) as x:
    for f in as_completed([x.submit(run,z) for z in [[k,m] for k,m in zip(ks,MS)]]): open('/tmp/coach/rr/seven.txt','a').write(f.result()+'\n')
open('/tmp/coach/rr/seven.txt','a').write('DONE\n')
