import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const s=await open({env:'prod',dir:'/tmp/qaPZ',user:fs.readFileSync('/tmp/prod/creds','utf8').split('\n')[0].trim(),pw:fs.readFileSync('/tmp/prod/creds','utf8').split('\n')[1].trim(),vp:{width:1440,height:950},dpr:2}); const p=s.page; const W=ms=>p.waitForTimeout(ms);
const api=(u,b)=>s.api(u,b?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}:undefined);
const src=(await api('/api/work-orders/view/339286d5-e6e2-4ce4-be38-8c3450f7c8cc')).json.data.work_order; const loc=await p.evaluate(()=>JSON.parse(localStorage.getItem('location')||'""'));
const f={co:src.company_id||src.company?.id,cu:src.customer_id||src.contact_id||src.customer?.id,ve:src.vehicle_id||src.vehicle?.id}; console.log(f,loc,Object.keys(src).filter(k=>/company|vehicle|customer|contact/.test(k)).join(' '));
const c=await api('/api/work-orders/create',{company_id:f.co,customer_id:f.cu,vehicle_id:f.ve,workplace_id:loc,start_date:new Date().toISOString().slice(0,10),is_vehicle_here:true}); console.log(JSON.stringify(c).slice(0,300)); const id=c.json?.data?.work_order_id; if(!id) process.exit(1); fs.writeFileSync('/tmp/coach/n/pwo.txt',id);
const T=t=>p.locator(`[data-test-id="${t}"]`); await p.goto(`https://app.shopview.com/workorders/${id}/lines`); await W(6000);
if(!await T('select_line_canned_line').count()) await T('button_new_line').first().click(); await W(1500); await T('select_line_canned_line').first().click(); await p.keyboard.type('ZZ Replace starter'); await W(1200); await p.keyboard.press('Enter'); await W(500); await p.getByText('New Line',{exact:true}).last().click().catch(()=>{}); await W(500);
await p.screenshot({path:'pl1.png'}); process.exit(0)
