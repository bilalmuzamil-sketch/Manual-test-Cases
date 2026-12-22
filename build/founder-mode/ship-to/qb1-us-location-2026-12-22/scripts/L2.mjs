import {boot,obs,X} from './U.mjs'; import fs from 'fs';
const H=await boot(); const p=H.p; const o=obs(); const R={};
const sw=async(name)=>{ for(let t=0;t<2;t++){ await p.goto('https://qb1.qa.shopview.com/dashboard'); await p.waitForTimeout(5000); await p.locator('[data-test-id=profile_menu_button]').click(); await p.waitForTimeout(1200); const it=p.locator('.q-menu .q-item',{hasText:'Change Location'}).first(); const ml=(await it.innerText()).replace(/\s+/g,' '); if(ml.includes(name.slice(0,18))){ await p.keyboard.press('Escape'); return; } await it.click(); await p.waitForTimeout(2000); await p.getByText(new RegExp(name.slice(0,18))).locator('visible=true').last().click(); await p.waitForTimeout(7000); } };
const dlgFields=async()=>p.evaluate(()=>{ const d=[...document.querySelectorAll('.q-dialog')].pop(); if(!d) return null; return {labels:[...d.querySelectorAll('.q-field__label, label, .text-subtitle1, .text-h6, h6, .q-toggle__label, .q-checkbox__label')].map(e=>e.innerText.replace(/\s+/g,' ').trim()).filter(Boolean), inputs:[...d.querySelectorAll('input')].map(i=>(i.getAttribute('aria-label')||'')+'='+(i.value||'').slice(0,40)).filter(x=>x!=='='), text:d.innerText.replace(/\s+/g,' ').slice(0,1500)}; });
const S=JSON.parse(fs.readFileSync(X+'/proof-state.json')), SD=JSON.parse(fs.readFileSync(X+'/sd-state.json'));
try{
  for(const [tag,loc,cust,wo] of [['us','ZZAUTOTEST Ship To US',S.company,S.wo],['ca','South Dallas Service Center',SD.company,SD.wo]]){
    await sw(loc);
    await p.goto(`https://qb1.qa.shopview.com/customers/${cust}`); await p.waitForTimeout(8000);
    const eb=p.locator('main button:visible').filter({hasText:/^\s*(edit|Edit)\s*$/}).first(); const eb2=p.locator('[data-test-id*=edit_customer i]:visible, button[aria-label*="Edit" i]:visible').first();
    if(await eb.count()) await eb.click(); else await eb2.click(); await p.waitForTimeout(4000);
    R[tag+'EditCustomer']=await dlgFields(); await H.shot(o,`l1${tag==='us'?'1':'2'}-${tag}-edit-customer.png`,`${loc}: Customers → ${tag==='us'?'ZZAUTOTEST ST-QBUS Proof':'ZZAUTOTEST ST-QBCA Labor'} → Edit (labels only, nothing saved)`,{fullPage:true});
    await p.keyboard.press('Escape'); await p.waitForTimeout(1500);
    await p.goto(`https://qb1.qa.shopview.com/workorders/${wo}/lines`); await p.waitForTimeout(8000);
    const st=p.getByText('Ship To',{exact:true}).first(); const box=await st.boundingBox(); if(box){ await p.mouse.click(box.x+40,box.y+box.height+14); await p.waitForTimeout(3000); }
    R[tag+'ShipToMenu']=await p.evaluate(()=>[...document.querySelectorAll('.q-menu .q-item, .q-dialog')].filter(e=>e.offsetParent).map(e=>e.innerText.replace(/\s+/g,' ').trim().slice(0,200)));
    const one=p.locator('.q-menu .q-item:visible').filter({hasText:/one-?off|new address|different address|Enter/i}).first(); if(await one.count()){ await one.click(); await p.waitForTimeout(3000); }
    R[tag+'ShipToDialog']=await dlgFields(); await H.shot(o,`l1${tag==='us'?'3':'4'}-${tag}-ship-to-window.png`,`${loc}: work order Ship To window (labels only, closed without saving)`,{fullPage:true});
    await p.keyboard.press('Escape'); await p.waitForTimeout(1000);
    await p.goto('https://qb1.qa.shopview.com/administration/taxes'); await p.waitForTimeout(7000); R[tag+'Taxes']=(await p.evaluate(()=>document.querySelector('main')?.innerText||'')).replace(/\s+/g,' ').slice(0,1200);
    await H.shot(o,`l1${tag==='us'?'5':'6'}-${tag}-settings-taxes.png`,`${loc}: Settings → Taxes`,{fullPage:true});
  }
}catch(e){ R.err=String(e).slice(0,300); }
fs.writeFileSync(X+'/L2.json',JSON.stringify(R,null,1)); console.log('done'); await H.b.browser.close();
