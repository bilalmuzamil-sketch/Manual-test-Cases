import {start} from '../q/ql.mjs'; const s=await start('st',{vp:{width:1440,height:1000},tag:'b'}); const log=(...a)=>console.log(...a);
const cut=async(o,n=420)=>(await o.txt()).slice(-n);
const Q=(k,fn)=>(async()=>{const o=await s.tab(s.W[k].id); const r=[]; o.p.on('request',q=>{if(q.method()==='POST'&&/shopcoach/.test(q.url())) r.push(q.url().split('/api/')[1].slice(0,90)+' '+(q.postData()||'').slice(0,160));}); try{ await fn(o); }catch(e){log(k,'ERR',e.message.slice(0,160));} await o.p.screenshot({path:`q-${k}.png`}); log('==',k,await cut(o),'\n  REQ',r.filter(x=>!/analytics|read|activity/.test(x)).join(' | ')); })();
await Promise.all([
 Q('y1',async o=>{ await o.T('shopcoach_question_dont_build').click(); await o.p.waitForTimeout(6000); log('y1 after dont build:',await cut(o,300)); log(await o.send('Replace the left headlight')); log(await o.idle(32000)); }),
 Q('y3',async o=>{ await o.T('shopcoach_question_best_guess').click(); await o.p.waitForTimeout(1500); log('y3 idle',await o.idle(40000)); }),
 Q('w3',async o=>{ await o.p.getByText('Details',{exact:true}).last().click(); await o.p.waitForTimeout(900); await o.p.locator('[data-test-id$="_ask"]').click(); await o.p.waitForTimeout(700); log('w3 box:',await o.box().inputValue()); await o.p.keyboard.type('why is it 2.5 hours?'); await o.p.keyboard.press('Enter'); log(await o.idle(35000)); }),
]); process.exit(0)
