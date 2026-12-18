import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const WO=process.argv[2]; const OUT='/home/user/Manual-test-Cases/build/sv14445-billto-discount-race-2026-12-18/ev/gap-slow-5000';
const cookies=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8'));
const s=await open({env:'staging',cookies,dir:'/tmp/qa14445',vp:{width:1600,height:1000}});
const p=s.page; const T0=Date.now(); const t=()=>((Date.now()-T0)/1000).toFixed(2); const L=(...a)=>console.log(t(),...a);
await p.evaluate(async()=>{await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',workplace_timezone:'America/Los_Angeles'})});
 localStorage.setItem('location','41369a91-00f8-4cef-95e3-cd0fe3cdaea3');localStorage.setItem('timezone','America/Los_Angeles');localStorage.setItem('country_code','US');});
p.on('request',r=>{const u=r.url(); if(/invoices\/create/.test(u)) L('REQ',r.method(),u.replace(/.*\/api/,''),(r.postData()||'').slice(0,100));});
p.on('response',r=>{const u=r.url(); if(/invoices\/create/.test(u)) L('RES',r.status());});
const v=await s.api('/api/work-orders/view/'+WO); const w=v.json?.data?.work_order||{}; L('BEFORE RETRY: WO',w.number,w.status_value,'invoice_id='+JSON.stringify(w.invoice_id),'is_invoice_created='+w.is_invoice_created,'billTo='+w.bill_to_company_name);
await s.go('/workorders/'+WO+'/lines'); await p.waitForTimeout(3000);
await p.screenshot({path:OUT+'/07-retry-start.png'});
const cb=await s.box('button_create_invoice_header'); L('create button',JSON.stringify(cb&&{x:cb.x})); await p.mouse.click(cb.x,cb.y); L('RETRY: clicked Create Invoice');
const cont=p.locator('.q-dialog button').filter({hasText:/^Continue$/}).first(); await cont.waitFor({timeout:15000}); L('warning shown'); await p.screenshot({path:OUT+'/08-retry-warning.png'});
await cont.click(); L('clicked Continue'); await p.waitForTimeout(5000); await p.screenshot({path:OUT+'/09-retry-done.png'});
const v2=await s.api('/api/work-orders/view/'+WO); const w2=v2.json?.data?.work_order||{}; L('AFTER RETRY: WO',w2.number,w2.status_value,'invoice_id='+JSON.stringify(w2.invoice_id),'is_invoice_created='+w2.is_invoice_created,'billTo='+w2.bill_to_company_name);
if(w2.invoice_id){ const inv=await s.api('/api/invoices/'+w2.invoice_id); L('invoice',inv.status,JSON.stringify(inv.json?.data?.invoice||inv.json?.data||{}).match(/"bill_to[^,]*,[^,]*/g)?.join(' ')||''); }
await s.browser.close();
