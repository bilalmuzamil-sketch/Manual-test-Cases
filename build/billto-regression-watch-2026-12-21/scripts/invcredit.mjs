import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const WP=PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a'; const E=PROD?'prod':'stg';
const SF=EV+`/${E}-state.json`; const st=JSON.parse(fs.readFileSync(SF)); const save=()=>fs.writeFileSync(SF,JSON.stringify(st,null,1));
const credPN=process.argv[2]; const s=await boot(WP); const p=s.page; const L=(...a)=>console.log(...a);
const fin=async()=>{ await p.goto(`${BASE}/workorders/${st.wo}/finance`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000); };
await fin();
if(!st.invoiced){ { const b=(await p.locator('[data-test-id="button_create_invoice"]').isVisible().catch(()=>false))?'button_create_invoice':'button_create_invoice_header'; await p.click('[data-test-id="'+b+'"]'); } await p.waitForTimeout(6000);
  await p.waitForTimeout(9000); L('inv log',s.log.filter(x=>/invoice/.test(x)).join(' ; ')); st.invoiced=1; save(); await s.browser.close(); process.exit(0); }
const txt=async()=> (await p.evaluate(()=>document.body.innerText)).replace(/\n+/g,' | ');
const t0=await txt(); const i=t0.indexOf('PARTS |'); L('BEFORE', t0.slice(i, i+600));
await shotWithRects(p,EV+`/${E}-01-invoice-before-credit.png`,{},1).catch(e=>p.screenshot({path:EV+`/${E}-01-invoice-before-credit.png`,fullPage:true}));
if(!st.credited){ await p.click('[data-test-id="button_wo_invoice_menu"]'); await p.waitForTimeout(1200);
  await p.locator('.q-menu .q-item',{hasText:'Issue Credit'}).click(); await p.waitForSelector('.q-dialog .q-card',{timeout:20000}); await p.waitForTimeout(3000);
  const rows=await p.$$eval('[data-test-id^="checkbox_select_parts_"]',els=>els.map(e=>({id:e.getAttribute('data-test-id'),row:(e.closest('tr')?.innerText||'').replace(/\s+/g,' ')})));
  L('rows',JSON.stringify(rows)); const row=rows.find(r=>r.row.includes(credPN)); if(!row) throw new Error('no row');
  await p.focus(`[data-test-id="${row.id}"]`); await p.keyboard.press('Space'); await p.waitForTimeout(1500);
  L('totals',await p.$eval('.q-dialog .q-card',e=>e.innerText.replace(/\s+/g,' ').slice(0,900)));
  await p.click('[data-test-id="radio_credit_memo_outcome_hold"]'); await p.fill('[data-test-id="input_credit_memo_reason"]','ZZAUTOTEST Bill To regression check');
  await p.waitForTimeout(800); await p.screenshot({path:EV+`/${E}-02-credit-dialog.png`});
  await p.click('[data-test-id="button_confirm_dialog"]'); await p.waitForTimeout(7000);
  L('credit log',s.log.filter(x=>/credit/.test(x)).join(' ; ')); st.credited=credPN; save(); await fin(); }
const t1=await txt(); const j=t1.indexOf('PARTS |'); L('AFTER', t1.slice(j, j+700)); const k=t1.indexOf('Financial Info'); L('FININFO', t1.slice(k,k+260));
await p.screenshot({path:EV+`/${E}-03-invoice-after-credit.png`,fullPage:true});
await s.close();
