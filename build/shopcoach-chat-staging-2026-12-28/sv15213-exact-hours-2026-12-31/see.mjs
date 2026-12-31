import {start} from '../q/ql.mjs'; import fs from 'fs';
const [,,k,out,h]=process.argv; const s=await start('st',{dpr:2,vp:{width:1280,height:+(h||1150)},tag:'e'}); const o=await s.tab(s.W[k].id); const p=o.p; const c=o.T('shopcoach_chat_page');
await c.getByText('Details',{exact:true}).first().waitFor({timeout:25000}); await p.waitForTimeout(1500); await c.getByText('Details',{exact:true}).first().click(); await p.waitForTimeout(1500); await p.mouse.move(5,5);
await p.screenshot({path:'pic/'+out+'.png'}); console.log((await o.txt()).slice(-1500)); console.log(s.W[k].id); process.exit(0)
