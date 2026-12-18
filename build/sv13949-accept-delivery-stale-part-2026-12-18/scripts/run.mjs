// MODE: edit | normal | deleted   — edit = line picked as A, edited on screen to B's number, then received at $25
import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [ENV,TAG,MODE]=process.argv.slice(2); const seed=JSON.parse(fs.readFileSync(`../ev/seed-${ENV}-${TAG}.json`,'utf8'));
const DPR=Number(process.env.DPR||2); const OUT=`/home/user/Manual-test-Cases/build/sv13949-accept-delivery-stale-part-2026-12-18/ev2/${ENV}-${TAG}-${MODE}`; fs.mkdirSync(OUT,{recursive:true});
const opts={env:ENV,dir:'/tmp/qa13949'+ENV+(process.env.D||''),vp:{width:1440,height:900},dpr:DPR};
if(ENV==='staging') opts.cookies=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); else { const [u,p]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); opts.user=u; opts.pw=p; }
const s=await open(opts); const p=s.page; const log=[]; const L=(...a)=>{const m=new Date().toISOString().slice(11,19)+' '+a.join(' '); log.push(m); console.log(m);};
if(ENV==='staging') await p.evaluate(async()=>{await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',workplace_timezone:'America/Los_Angeles'})}); localStorage.setItem('location','41369a91-00f8-4cef-95e3-cd0fe3cdaea3');localStorage.setItem('timezone','America/Los_Angeles');localStorage.setItem('country_code','US');});
L('MARKER',JSON.stringify(await s.marker()));
p.on('request',r=>{if(r.method()==='POST'&&/\/api\/(inventory|orders)/.test(r.url())) L('REQ',r.url().replace(/.*\/api/,''),(r.postData()||'').slice(0,400));});
p.on('response',async r=>{if(r.request().method()==='POST'&&/\/api\/(inventory|orders)/.test(r.url())){ let t=''; try{t=(await r.text()).slice(0,200)}catch(e){} L('RES',r.status(),r.url().replace(/.*\/api/,''),t);}});
const ids=async re=>p.evaluate(r=>[...document.querySelectorAll('[data-test-id]')].filter(e=>e.getBoundingClientRect().width>0).map(e=>e.getAttribute('data-test-id')).filter(x=>new RegExp(r).test(x)),re);
const apiParts=async()=>{ const r=await s.api('/api/inventory/parts?search='+seed.pre); const j=r.body||r.json||r; const c=(j?.data?.collection)||[]; if(!c.length) L('api raw',JSON.stringify(r).slice(0,200)); return c.map(x=>({pn:x.part_number,qty:x.quantity,cost:x.purchase_price,id:x.id})); };
const invShot=async(name)=>{ await s.go(`/parts/inventory?search=${seed.pre}`); await p.waitForTimeout(4000);
  const m=await p.evaluate(pre=>{ const ths=[...document.querySelectorAll('thead th')]; const ix=t=>ths.findIndex(h=>h.innerText.trim().startsWith(t)); const iq=ix('Total Qty'), ic=ix('Avg Cost'), ip=ix('Part Number'), id=ix('Description');
    const R=e=>{const b=e.getBoundingClientRect(); return [b.left,b.top,b.right,b.bottom];}; const o={};
    for(const tr of document.querySelectorAll('tbody tr')){ const t=tr.innerText; for(const l of ['A','B']) if(t.includes(pre+'-'+l)){ const td=tr.children; o['row'+l]=R(tr); if(iq>=0) o['qty'+l]=R(td[iq]); if(ic>=0) o['cost'+l]=R(td[ic]); if(ip>=0) o['pn'+l]=R(td[ip]); if(id>=0) o['desc'+l]=R(td[id]); } }
    return o; },seed.pre);
  const o={}; for(const [k,v] of Object.entries(m)) o[k]=v.map(x=>Math.round(x*DPR*100)/100);
  await p.screenshot({path:`${OUT}/${name}.png`}); fs.writeFileSync(`${OUT}/${name}.json`,JSON.stringify(o,null,1)); L('marks',name,Object.keys(o).join(','));
  const rows=await p.evaluate(pre=>[...document.querySelectorAll('tr')].filter(t=>t.innerText.includes(pre)).map(t=>t.innerText.replace(/\s+/g,' | ').slice(0,220)),seed.pre); rows.forEach(r=>L('ROW',r));
  const hdr=await p.evaluate(()=>[...document.querySelectorAll('thead th')].map(t=>t.innerText.trim()).join(' | ')); L('HEADER',hdr);
  L('API parts',JSON.stringify(await apiParts())); };
await invShot('00-inventory-before');
if(MODE!=='normal'){
  await s.go(`/order/${seed.orderId}`); await p.waitForTimeout(4000);
  const ed=(await ids('^button_edit_order_item_'))[0];
  await shotWithRects(p,`${OUT}/01-order-line-A.png`,{line:{text:new RegExp(seed.pre+'-A'),closest:'tr,.q-tr'},edit:{sel:`[data-test-id="${ed}"]`}},DPR);
  await p.click(`[data-test-id="${ed}"]`); await p.waitForTimeout(2000);
  await p.click('[data-test-id="select_part"]'); await p.waitForTimeout(400); await p.keyboard.press('Control+A'); await p.keyboard.press('Backspace'); await p.keyboard.type(seed.B.number,{delay:30}); await p.waitForTimeout(2500);
  await p.locator('.q-menu .q-item').filter({hasText:'Inventory'}).filter({hasText:seed.B.number}).first().click(); await p.waitForTimeout(1200);
  const fields=p.locator('.q-dialog .q-field'); L('dialog fields',await fields.count());
  const costF=fields.nth(3); await costF.click(); await p.keyboard.press('Control+A'); await p.keyboard.type('25'); await p.keyboard.press('Tab'); await p.waitForTimeout(500);
  L('cost field value',await costF.locator('input').inputValue());
  await shotWithRects(p,`${OUT}/02-edit-to-B.png`,{field:{sel:'[data-test-id="select_part"]',closest:'.q-field'},save:{sel:'[data-test-id="button_save_order_item"]'},cost:{sel:'.q-dialog .q-field',nth:3}},DPR);
  await p.click('[data-test-id="button_save_order_item"]'); await p.waitForTimeout(3000);
  await shotWithRects(p,`${OUT}/03-order-line-B.png`,{line:{text:new RegExp(seed.pre+'-B'),closest:'tr,.q-tr'}},DPR);
}
if(MODE==='deleted'){
  await s.go(`/parts/inventory?search=${seed.A.number}`); await p.waitForTimeout(4000);
  const hb=await s.box(`button_part_history_${seed.A.id}`); L('history btn',JSON.stringify(hb));
  await p.mouse.click((hb.bx??hb.x)+260,hb.y); await p.waitForTimeout(2500);
  await shotWithRects(p,`${OUT}/03b-delete-A.png`,{del:{sel:'[data-test-id="button_delete_part"]'},pn:{sel:'.q-dialog [data-test-id="select_catalogue_part"]',closest:'.q-field'}},DPR);
  const st=await s.confirm('button_delete_part',{shotPrefix:`${OUT}/03c-delete-confirm`}).catch(e=>({err:e.message})); L('delete confirm',JSON.stringify(st).slice(0,400));
  await p.waitForTimeout(3000); L('API parts after delete',JSON.stringify(await apiParts()));
}
// receive from the PO page
await s.go(`/order/${seed.orderId}`); await p.waitForTimeout(4000);
await p.click('[data-test-id="button_receive_order"]'); await p.waitForTimeout(4000); L('url',p.url());
L('receive ids',JSON.stringify(await ids('invoice|cost_|qty_|receive|checkbox_item|tax_')));
await p.screenshot({path:`${OUT}/04-receive-open.png`});
const inv=(await ids('^input_invoice'))[0]; if(inv){ await p.click(`[data-test-id="${inv}"]`); await p.keyboard.type('ZZ13949-'+String(Date.now()).slice(-6)); }
const cost=(await ids('^input_cost_'))[0]; if(cost){ await p.click(`[data-test-id="${cost}"]`,{clickCount:3}); await p.keyboard.press('Control+A'); await p.keyboard.type('25'); await p.keyboard.press('Tab'); }
await p.waitForTimeout(800);
const btn=(await ids('^button_receive'))[0]; L('receive button',btn);
await shotWithRects(p,`${OUT}/05-receive-filled.png`,{cost:{sel:'[data-test-id^="currency_text_cost_"]'},btn:{sel:`[data-test-id="${btn}"]`},pn:{text:`${seed.pre}-${MODE==='normal'?'A':'B'}`}},DPR);
const st=await s.confirm(btn,{shotPrefix:`${OUT}/06-confirm`}).catch(e=>({err:e.message})); L('confirm steps',JSON.stringify(st).slice(0,300));
await p.waitForTimeout(4000); await p.screenshot({path:`${OUT}/07-after-receive.png`}); L('url after',p.url());
await invShot('08-inventory-after');
fs.writeFileSync(`${OUT}/log.txt`,log.join('\n')); await s.close();
