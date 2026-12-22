import { session, ST, putShot } from './pics.mjs';
import fs from 'fs';
const key=process.argv[2]; const R=ST[key].records; const W=R.wos?.A;
const s=await session(key, key==='10005797'?{video:'/tmp/claude-0/s/009377708766/scratchpad/st/vid797'}:{});
const p=s.page; const out={};
const btns=async()=>p.evaluate(()=>[...document.querySelectorAll('button,[role=tab],.q-tab,a.q-item, .q-expansion-item__container .q-item')].filter(e=>e.offsetParent).map(e=>(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim()).filter(Boolean).slice(0,80));
try{
 if(key==='10005786'){ await s.go(`/workorders/${W.id}`,7000); await s.snap('01-work-order','Work order '+W.number+' (Estimate) for ST-S-10005786 Customer, Lines tab'); await p.getByRole('tab',{name:/Finance/}).first().click(); await p.waitForTimeout(4000); await s.snap('02-finance-tab','Work order '+W.number+' Finance tab: tax name, tax amount and total',{full:true}); }
 if(key==='10005787'){ await s.go(`/workorders/${W.id}`,7000); out.btns=await btns(); await s.snap('01-work-order','Work order '+W.number+' for ST-S-10005787 Customer as it opens'); }
 if(key==='10005790'){ await s.go(`/customers/${R.company_id}/invoices`,7000); await s.snap('01-customer-invoices-tab','Customer ST-S-10005790 Customer, Invoices tab, showing invoice of work order '+W.number); }
 if(key==='10005797'){ await s.go(`/customers/vehicle/${R.vehicle_id}`,7000); out.btns=await btns(); await s.snap('01-asset-page','Asset '+R.asset+' page for ST-S-10005797 Customer'); }
 if(key==='10005776'){ await s.go(`/accounting/sales/invoices`,8000); out.btns=await btns(); await s.snap('01-accountinghub-invoices','AccountingHub, Sales, Invoices list'); }
 if(key==='10005789'){ await s.go(`/reports/sales-tax/invoices`,9000); out.btns=await btns(); await s.snap('01-sales-tax-report','Reports, Sales Tax, Invoices view as it opens'); }
} catch(e){ out.err=String(e).slice(0,400); try{ await s.snap('zz-error-state','error state: '+out.err);}catch{} }
finally{ fs.writeFileSync(`ui-${key}.json`, JSON.stringify(out,null,1)); await s.close(); }
console.log(JSON.stringify(out).slice(0,2500));
