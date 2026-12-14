// QA lead's route, done in the screens: pay S2-43758's invoice (API, cash), then Customers > 10 Trucking > Payments > delete that payment.
// Then read the work order's status and its invoices. Staging, ZZAUTOTEST only.
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const OUT='/home/user/Manual-test-Cases/build/technician-production/staging-records-2026-12-14/ui2'; fs.mkdirSync(OUT,{recursive:true});
const P=JSON.parse(fs.readFileSync('probe3-out.json')).o; const WO=P.wo, ACCT=P.acct, CUST=JSON.parse(fs.readFileSync('probe3-out.json')).log.find(x=>x.p.startsWith('/api/work-orders/create'));
const b = await bootOrigin({ app:'https://app.staging.shopview.com', apiHost:'api.staging.shopview.com', ssoFile:'/tmp/qa-cookies/lead-sso.txt', route:'/customers' });
const { page } = b; const o={}; let n=0; const shot=async t=>{const f=`${OUT}/${String(++n).padStart(2,'0')}-${t}.png`; await page.screenshot({path:f}); return f;};
await page.evaluate(() => localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')));
const call=(m,u,body)=>page.evaluate(async([m,u,body])=>{const r=await fetch('https://api.staging.shopview.com'+u,{method:m,credentials:'include',headers:{Accept:'application/json','Content-Type':'application/json'},body:body?JSON.stringify(body):undefined});let j=null;try{j=await r.json();}catch{}return {st:r.status,j};},[m,u,body]);
await call('POST','/api/iam/change-location',{workplace_id:'b3c8c820-f815-4cf1-8938-10956c5ee71a',workplace_timezone:'America/Edmonton'});
const wov=async()=>{const r=await call('GET','/api/work-orders/view/'+WO);return r.j?.data?.work_order?.status;};
const un=await call('GET',`/api/customer-account/list-unpaid-transaction?accountId=${ACCT}&openOnly=true`);
const rows=un.j?.data?.response?.collection||[]; const row=rows.find(x=>x.invoice_display_number==='S2-43758'); o.row=row&&{id:row.id,balance:row.balance};
const today=new Date().toISOString().slice(0,10);
const pay0=null; o.statusBefore=await wov(); const pay= o.statusBefore==='Paid' ? {st:'skipped (already paid by ZZPROBE4)',j:null} : await call('POST','/api/customer-account/create-customer-payment',{account_id:ACCT,payment_date:today+' 12:00:00',payment_method:'CASH',reference_number:'ZZPROBE4',description:'ZZAUTOTEST probe4 payment',transactions:[{...row,transaction_payment_amount:Number(row.balance)}],primary_id:row.id,new_credit:0,new_deposit:0,applied_credits:[],applied_deposits:[],ibs_batch_id:null,payment_amount:Number(row.balance)});
o.pay=[pay.st,JSON.stringify(pay.j).slice(0,150)]; o.statusAfterPay=await wov();
// customer page: find company id from the WO
const w=(await call('GET','/api/work-orders/view/'+WO)).j?.data?.work_order||{}; const cid=w.company_id||w.company?.id; o.cid=cid;
await page.goto('https://app.staging.shopview.com/customers/'+cid,{waitUntil:'domcontentloaded'}); await page.waitForTimeout(7000); await shot('customer');
const tab=page.getByText(/^Payments \(\d+\)$/).first(); await tab.click().catch(e=>o.tabErr=String(e).slice(0,100)); await page.waitForTimeout(5000); await shot('payments-tab');
o.tableHead=(await page.locator('thead').first().innerText().catch(()=>'')).replace(/\s+/g,' '); const r=page.locator('tbody tr').filter({hasText:/ZZPROBE4|\$700\.00/}).first(); o.rowFound=await r.count(); o.rowText=(await r.innerText().catch(()=>'')).replace(/\s+/g,' ');
await r.hover().catch(()=>{}); await page.waitForTimeout(600);
const icons=r.locator('button, i, .q-icon'); o.rowIcons=(await icons.allInnerTexts().catch(()=>[])).map(t=>t.trim()).filter(Boolean);
const del=r.locator('button:has-text("delete"), i:has-text("delete"), [aria-label*="delete" i], button:has-text("Delete")').first();
await del.click({timeout:8000}).catch(e=>o.delErr=String(e).slice(0,120)); await page.waitForTimeout(1500); await shot('delete-dialog');
o.dialog=(await page.locator('.q-dialog').innerText().catch(()=>'')).replace(/\s+/g,' ').slice(0,600);
const reason=page.locator('.q-dialog textarea, .q-dialog input[type=text]').first(); if(await reason.count()) { await reason.fill('ZZAUTOTEST probe4: QA lead route'); }
const ok=page.locator('.q-dialog button').filter({hasText:/Reverse|Delete|Confirm|Yes/}).last(); o.okText=await ok.innerText().catch(()=>null);
await ok.click({timeout:8000}).catch(e=>o.okErr=String(e).slice(0,120)); await page.waitForTimeout(5000); await shot('after-delete');
o.statusAfterDelete=await wov();
const L=(await call('GET','/api/invoices/list?pagination[page]=1&pagination[rowsPerPage]=100')).j?.data?.collection||[]; o.invoices=L.filter(i=>i.work_order_id===WO).map(i=>[i.invoice_display_number,i.status]);
await page.goto('https://app.staging.shopview.com/workorders/'+WO,{waitUntil:'domcontentloaded'}); await page.waitForTimeout(7000); await shot('wo-after');
o.header=(await page.locator('main').innerText().catch(()=>'')).replace(/\n+/g,' | ').slice(0,500);
fs.writeFileSync(OUT+'/ui2.json',JSON.stringify(o,null,1)); console.log(JSON.stringify(o,null,1));
await b.browser.close();
