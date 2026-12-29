import { hiDpi, APP, ver } from './lib.mjs';
import fs from 'fs';
export const OUTROOT='/home/user/Manual-test-Cases/build/po-receiving/staging-look-2026-12-29';
export async function open(key='admin', tz='America/Edmonton'){ const b=await hiDpi('/dashboard', key, tz); b.version=null; return b; }
export async function go(page, route, wait=6000){ await page.goto(APP+route, {waitUntil:'domcontentloaded'}); await page.waitForTimeout(wait); try{ await page.waitForLoadState('networkidle',{timeout:15000}); }catch{} }
export async function snap(page, key, name, {full=true}={}){ const dir=OUTROOT+'/'+key; fs.mkdirSync(dir,{recursive:true}); const p=dir+'/'+name+'.png'; await maskMail(page); await page.screenshot({path:p, fullPage:full}); return key+'/'+name+'.png'; }
export async function mainText(page){ return page.evaluate(()=>(document.querySelector('main')||document.body).innerText.replace(/\s+/g,' ').slice(0,3000)); }
export { ver, APP };
export async function impersonate(page, userId){
  await go(page, '/impersonate-user/'+userId, 9000);
  for(let i=0;i<10;i++){ if(!/impersonate-user/.test(page.url())) break; await page.waitForTimeout(2000); }
  const who = await page.evaluate(()=>{ try{ const w=JSON.parse(localStorage.getItem('fe_permissions_wrapper')||'null'); const d=w?.data??w; const u=JSON.parse(localStorage.getItem('user')||'null'); return {n:(d?.fe_permissions||[]).length, slug:d?.template_slug, name:[u?.data?.details?.first_name,u?.data?.details?.last_name].join(' ')}; }catch(e){return {err:String(e)}} });
  return {url:page.url(), who};
}
export async function exitImpersonation(page){ await page.evaluate(async()=>{ try{ await fetch('https://api.staging.shopview.com/api/exit-switch-user',{method:'POST',credentials:'include'});}catch(e){} }); }
// UI receive on the PO Receive screen. keep: list of order_item_ids to receive (others unticked). qty: {itemId: n}
export async function uiReceive(page, orderId, invNo, {keep=null, qty={}, dateStr=null, note='ZZAUTOTEST'}={}){
  let resp=null; const h=async r=>{ if(r.request().method()==='POST' && /orders|deliver|receive/.test(r.url()) && !/receive-view|assign-vendor|part-number/.test(r.url())) resp={url:r.url().split('/api/')[1], status:r.status(), body:(await r.text()).slice(0,400), sent:(r.request().postData()||'').slice(0,600)}; };
  page.on('response', h);
  await go(page, `/order/${orderId}?receive=1`, 8000);
  const items = await page.evaluate(()=>[...document.querySelectorAll('[data-test-id^=checkbox_item_]')].map(e=>({id:e.getAttribute('data-test-id').replace('checkbox_item_',''), checked:e.getAttribute('aria-checked')})));
  if(keep){ for(const it of items){ const want=keep.includes(it.id); const on=it.checked==='true'; if(want!==on) await page.click(`[data-test-id=checkbox_item_${it.id}]`); } }
  for(const [id,n] of Object.entries(qty)){ const f=page.locator(`[data-test-id=input_qty_${id}]`); await f.fill(String(n)); }
  await page.fill(`[data-test-id=input_invoice_${orderId}]`, invNo);
  if(dateStr){ const d=page.locator(`[data-test-id=date_input_invoice_date_${orderId}]`); await d.fill(dateStr); await page.keyboard.press('Tab'); }
  const noteEl=page.locator(`[data-test-id=input_note_${orderId}]`); if(await noteEl.count()) await noteEl.fill(note);
  await page.waitForTimeout(800);
  const btn=page.locator(`[data-test-id=button_receive_po_${orderId}]`); const dis=await btn.isDisabled();
  if(dis) { page.off('response',h); return {ok:false, why:'receive button disabled', items}; }
  await btn.click(); await page.waitForTimeout(3000);
  // confirmation dialogs (e.g. received more than ordered)
  for(let i=0;i<3;i++){ const c=page.locator('.q-dialog button:has-text("Confirm"), .q-dialog button:has-text("Yes"), .q-dialog button:has-text("Receive"), .q-dialog button:has-text("Continue")'); if(await c.count()){ await c.last().click().catch(()=>{}); await page.waitForTimeout(2500);} }
  await page.waitForTimeout(3000); page.off('response',h);
  return {ok: resp?.status<300, resp, items};
}
// hide any e-mail address on the picture (text nodes and input values)
export async function maskMail(page){ return page.evaluate(()=>{ let n=0; const re=/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/g; const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT); const L=[]; while(w.nextNode()) L.push(w.currentNode); for(const t of L){ if(re.test(t.nodeValue)){ re.lastIndex=0; t.nodeValue=t.nodeValue.replace(re,'[email hidden]'); n++; } re.lastIndex=0; } return n; }); }
