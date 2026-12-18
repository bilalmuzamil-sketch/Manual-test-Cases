import {start,seeded,EV} from './lib.mjs';
const s=await start(); const p=s.page; const w=seeded().find(x=>x.number==='S-46090');
await p.goto('https://app.staging.shopview.com/workorders/'+w.id+'/finance',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000);
console.log((await s.ids()).filter(x=>/deposit|payment|remove|delete|reverse|transaction|menu/.test(x)&&!/nav|clock/.test(x)).join(' | '));
const t=await p.$('[data-test-id="table_invoice_finance"]'); console.log((await p.$eval('[data-test-id="table_invoice_finance"]',e=>e.innerText).catch(()=>'')).replace(/\s+/g,' ').slice(-600));
await p.click('[data-test-id="button_wo_invoice_menu"]'); await p.waitForTimeout(1000); console.log('menu',(await p.locator('.q-menu').allInnerTexts()).join('/').replace(/\s+/g,' '));
await p.screenshot({path:EV+'/x4.png',fullPage:false}); await s.close();
