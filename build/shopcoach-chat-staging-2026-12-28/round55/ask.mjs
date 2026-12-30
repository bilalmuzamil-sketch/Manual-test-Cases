// on screen: Details > Ask about this line > type > send
import {start} from '../q/ql.mjs';
const [,,k,msg]=process.argv; const s=await start('st',{dpr:2,vp:{width:1280,height:1000},tag:'r54'+k}); const o=await s.tab(s.W[k].id); const p=o.p;
await p.getByText('Details',{exact:true}).last().waitFor({timeout:30000}); await p.waitForTimeout(1200); await p.getByText('Details',{exact:true}).last().click(); await p.getByText('Ask about this line').last().click(); await p.waitForTimeout(1500);
console.log('PREFILL',JSON.stringify(await o.box().inputValue())); await p.keyboard.type(msg); await p.screenshot({path:'ask1.png'}); await p.keyboard.press('Enter'); await p.waitForTimeout(9000); console.log((await o.txt()).slice(-500)); await p.screenshot({path:'ask2.png'}); process.exit(0)
