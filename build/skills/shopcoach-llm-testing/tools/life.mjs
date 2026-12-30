import {start} from '../q/ql.mjs'; import {execSync} from 'child_process'; const s=await start('st',{dpr:1,vp:{width:1440,height:950},tag:'life'}); const W=ms=>new Promise(r=>setTimeout(r,ms));
const see=async(o,n)=>{const x=await o.txt().catch(()=>'(no chat)'); const m=await o.p.evaluate(()=>[...document.querySelectorAll('.q-notification,[role=alert]')].map(e=>e.innerText.replace(/\s+/g,' ')).join(' || ')); console.log(n,'| add:',await o.T('shopcoach_plan_add').last().innerText({timeout:900}).catch(()=>'-'),'| last:',x.slice(-300),'| note:',m)};
const T={}; for(const k of ['kc_b','kc_e','kc_f']){T[k]=await s.tab(s.W[k].id); await see(T[k],k+' before');}
console.log(execSync('cd /tmp/coach/q && python3 life.py go').toString().split('\n').filter(x=>!/^(login|loc|Staging)/.test(x)).join('\n'));
for(const k of ['kc_b','kc_e','kc_f']){ const o=T[k]; await o.T('shopcoach_plan_add').last().click({timeout:4000}).catch(e=>console.log(k,'no add click')); } await W(6000);
for(const k of ['kc_b','kc_e','kc_f']){ await see(T[k],k+' pressed Add'); await T[k].p.screenshot({path:'life_'+k+'.png'});}
process.exit(0)
