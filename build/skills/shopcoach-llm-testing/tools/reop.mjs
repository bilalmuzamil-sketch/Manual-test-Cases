import {start} from '../q/ql.mjs'; import {execSync} from 'child_process'; const s=await start('st',{dpr:1,vp:{width:1440,height:950},tag:'life'}); const W=ms=>new Promise(r=>setTimeout(r,ms));
const see=async(o,n)=>{const x=await o.txt().catch(()=>'(no chat)'); const m=await o.p.evaluate(()=>[...document.querySelectorAll('.q-notification,[role=alert]')].map(e=>e.innerText.replace(/\s+/g,' ')).join(' || ')); console.log(n,'| box:',await o.box().count(),'| add:',await o.T('shopcoach_plan_add').last().innerText({timeout:900}).catch(()=>'-'),'| last:',x.slice(-330),'| note:',m)};
const py=c=>execSync(`cd /tmp/coach/q && python3 -c "
import sys; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace(\\"if __name__=='__main__':\\",\\"if False:\\"))
${c}"`).toString().trim().split('\n').pop();
const id=s.W.kc_f.id; const a=await s.tab(id); await see(a,'complete, reloaded'); await a.p.screenshot({path:'reop1.png'});
console.log(py(`print(api('POST','/api/work-orders/change-status',{'id':W['kc_f']['id'],'status':'in_progress'})[0])`)); await W(3000); await see(a,'reopened, same tab');
const b=await s.tab(id); await see(b,'reopened, new tab'); await b.T('shopcoach_plan_add').last().click({timeout:4000}).catch(e=>console.log('no add')); await W(6000); await see(b,'pressed Add');
process.exit(0)
