import {open,Q} from './qb.mjs'; const T='/tmp/claude-0/s/009377708766/scratchpad/look/';
const h=await open(), p=h.p; await p.goto(Q+'/login?deeplinkcompanyid=1',{waitUntil:'domcontentloaded',timeout:40000}).catch(e=>console.log(String(e).slice(0,100)));
const el=p.getByText('STAGING Canada',{exact:true}).first(); await el.waitFor({timeout:25000}).catch(()=>{}); console.log(p.url().split('?')[0],'|',(await h.text()).replace(/\s+/g,' ').slice(0,500));
if(await el.isVisible()){ await el.click(); await p.waitForURL(/qbo\.intuit\.com\/app/,{timeout:30000}).catch(()=>{}); await p.waitForTimeout(5000); console.log('after',p.url().split('?')[0],(await h.ctx.cookies()).find(c=>/currentcompanyid/.test(c.name))?.value); if(/\/app/.test(p.url())) await h.save(); }
await h.shot(T+'qbpick.png'); await h.b.close();
