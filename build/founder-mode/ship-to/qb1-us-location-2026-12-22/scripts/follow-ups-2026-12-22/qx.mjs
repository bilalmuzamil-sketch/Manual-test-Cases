// shared QBO helpers for follow-ups
import fs from 'fs';
export function mk(ctx,dir){ const {H,p,o,R,waitFor,QBO}=ctx; fs.mkdirSync(dir,{recursive:true});
  const txt=async()=>(await H.text()).replace(/\n+/g,' | ');
  const net={tag:'none',hits:[]};
  p.on('response',async r=>{ try{ const ct=r.headers()['content-type']||''; if(!/json/.test(ct)) return; const t=await r.text(); if(t.length>400000) return; const m=t.match(/"shipAddress"\s*:\s*\{[^}]*\}|"shippingAddress"\s*:\s*"[^"]*"|"shipAddr"\s*:\s*\{[^}]*\}/g); if(!m) return; const ref=(t.match(/"referenceNumber"\s*:\s*"[^"]*"/)||[''])[0]; net.hits.push({tag:net.tag,ref,ship:[...new Set(m)].slice(0,3)}); }catch{} });
  const form=async()=>p.evaluate(()=>({ta:[...document.querySelectorAll('textarea')].filter(e=>e.offsetParent&&e.value).map(e=>[e.getAttribute('aria-label')||e.id||e.name,e.value.replace(/\n/g,' / ')]), labels:[...document.querySelectorAll('label,div,span')].filter(e=>e.offsetParent&&!e.children.length&&/^(Shipping to|Ship to|Shipping address|Billing address)$/i.test(e.textContent.trim())).map(e=>e.textContent.trim())}));
  const openCust=async(name)=>{ await p.goto(QBO+'/app/customers',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(12000); const box=p.locator('#simple-search-input').last(); await box.fill(name); await p.keyboard.press('Enter'); await p.waitForTimeout(7000); await p.getByText(name,{exact:true}).first().click({force:true}); await p.waitForTimeout(14000); await closeTour(); };
  const closeTour=async()=>{ for(let i=0;i<4;i++){ const pop=p.locator('div,section').filter({hasText:/^View transaction details/}).locator('visible=true'); const t=p.getByText('View transaction details',{exact:true}).locator('visible=true'); if(!(await t.count())) return; const box=t.first().locator('xpath=ancestor::*[.//button][1]'); const close=box.locator('button[aria-label*="lose" i],button:has(svg)').first(); if(await close.count()) await close.click({force:true}).catch(()=>{}); else await p.keyboard.press('Escape'); await p.waitForTimeout(1500); } };
  const openRow=async(ref,tag)=>{ net.tag=tag; const row=p.locator('tr,[role=row]').filter({hasText:ref}).first(); await row.locator('text=/View\\/Edit|^View$/').first().click(); await waitFor(new RegExp(ref.replace(/[-]/g,'.')),150); await p.waitForTimeout(12000); return p.url(); };
  const tz=async()=>{ const cdp=await H.ctx.newCDPSession(p); await cdp.send('Emulation.setTimezoneOverride',{timezoneId:'America/Edmonton'}); };
  return {txt,net,form,openCust,openRow,tz,closeTour};
}
