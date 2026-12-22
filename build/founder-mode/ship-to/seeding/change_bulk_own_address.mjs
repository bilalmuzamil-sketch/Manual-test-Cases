import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs'; import fs from 'fs';
const APP='https://sv13430.qa.shopview.com', RES='/home/user/Manual-test-Cases/build/founder-mode/ship-to/seeding/results/'; const R={};
const b=await bootOrigin({app:APP,apiHost:'sv13430api.qa.shopview.com',ssoFile:'/tmp/cln-qa13430/sso.txt',label:'addr',route:'/dashboard',key:'admin'}); const p=b.page; p.setDefaultTimeout(20000);
const api=async(m,u,body)=>p.evaluate(async({m,u,body})=>{ const o={method:m,credentials:'include',headers:{Accept:'application/json'}}; if(body){o.headers['Content-Type']='application/json';o.body=JSON.stringify(body);} const r=await fetch('https://sv13430api.qa.shopview.com/api/'+u,o); return {s:r.status,j:await r.json().catch(()=>null)}; },{m,u,body});
const net=[]; p.on('response',async r=>{ const q=r.request(); if(q.method()==='POST'&&/customers\/change/.test(r.url())) net.push([r.status(),(q.postData()||'').slice(0,400)]); });
for(const k of (process.env.ONLY||'ST-V36-2,ST-V36-4,ST-V36-5').split(',')){ const S=R[k]={}; const res=JSON.parse(fs.readFileSync(RES+k+'.json')); const C=res.customerId;
 try{
  const before=(await api('GET','customers/'+C)).j?.data?.company; S.before=[before.address_1,before.city,before.state_or_province,before.postal_code,before.country_code];
  await p.goto(APP+'/customers/'+C,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(15000);
  await p.click('[data-test-id=button_edit_customer]'); await p.waitForTimeout(6000);
  const a1=p.locator('.q-dialog [data-test-id=input_customer_address_1]'); const i1=(await a1.locator('input').count())?a1.locator('input').first():a1; await i1.fill('1000 KLO Road');
  const pc=p.locator('.q-dialog [data-test-id=input_customer_postal_code]'); const i2=(await pc.locator('input').count())?pc.locator('input').first():pc; await i2.fill('V1Y 4X8');
  await p.waitForTimeout(800); await p.click('[data-test-id=button_save_customer]'); await p.waitForTimeout(5000);
  S.dlgAfter=await p.locator('.q-dialog').count(); if(S.dlgAfter){ await p.screenshot({path:k+'-save.png'}); S.err2=await p.evaluate(()=>[...document.querySelectorAll('.q-dialog .q-field--error, .q-dialog [role=alert], .q-notification')].map(e=>e.innerText.replace(/\s+/g,' ')).join(' | ')); S.vals=await p.evaluate(()=>[...document.querySelectorAll('.q-dialog input')].filter(e=>e.offsetParent).map(e=>e.value).slice(0,8)); } S.dlgText=S.dlgAfter?(await p.locator('.q-dialog').last().innerText()).replace(/\s+/g,' ').slice(0,400):null;
  const after=(await api('GET','customers/'+C)).j?.data?.company; S.after=[after.address_1,after.city,after.state_or_province,after.postal_code,after.country_code];
  S.yard=JSON.stringify((await api('GET',`customers/${C}/ship-to-addresses`)).j?.data?.map(a=>[a.name,a.address_1,a.postal_code]));
  for(const n of [1,res.count]){ const w=(await api('GET','work-orders/view/'+res.items[n].id)).j?.data?.work_order; S['wo'+n]=[w.display_number,w.status,JSON.stringify(w.ship_to).slice(0,300)]; }
 }catch(e){ S.err=String(e).slice(0,300); }
}
R.net=net; fs.writeFileSync('addr4.json',JSON.stringify(R,null,1)); await b.browser.close();
