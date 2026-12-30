import sys; K=sys.argv[1]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:").replace('time.time()-T<150','time.time()-T<240'))
if K=='344':
    W['x344']={'id':'b453efde-4c6f-4683-b810-2aa3e34a71c0','n':'S-83852'}; r=run(['x344','Try Draft 3 again.','Try Draft 5 again.'])
    r='\n'.join(x[:230] for x in r.split('\n') if x.strip().startswith('>') or 'SC:' in x or 'failed' in x)
else:
    k='rv_15320_'+K; mk([k],{'make':'Freightliner','model':'Cascadia','year':'2019'}); r=run([k,"Truck won't start. Diagnose it, and replace the starter if it is bad.",'Remove the diagnosis.','Go ahead with the starter.']); r='\n'.join(x[:260] for x in r.split('\n'))
open('/tmp/coach/rr/four.txt','a').write('## '+K+'\n'+r+'\n')
