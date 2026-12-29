import {start} from '../q/ql.mjs'; const s=await start('st',{dpr:1,vp:{width:1280,height:1000},tag:'k'}); const o=await s.tab(s.W['es_b'].id); const p=o.p; await p.getByText('Approve',{exact:true}).first().waitFor({timeout:30000}); await p.waitForTimeout(1500);
const act=()=>p.evaluate(()=>{const e=document.activeElement; const r=e.getBoundingClientRect(); return [e.tagName,(e.getAttribute('aria-label')||e.innerText||e.value||e.placeholder||'').trim().slice(0,46),e.getAttribute('data-test-id')||'',getComputedStyle(e).outlineStyle+' '+getComputedStyle(e).boxShadow.slice(0,24)].join(' | ')});
const dlg=()=>p.evaluate(()=>[...document.querySelectorAll('.q-dialog,[role=dialog]')].filter(e=>e.getBoundingClientRect().width).map(e=>e.innerText.replace(/\s+/g,' ').slice(0,160)));
const sh=n=>p.screenshot({path:`/tmp/coach/n/kb_${n}.png`});





const H=()=>p.evaluate(()=>[1,2,3].map(n=>{const g=t=>{const e=document.querySelector(`[data-test-id="shopcoach_plan_line_${n}_${t}"]`);return e?(e.innerText||e.value||'').trim():'-'}; return g('hours')+'/'+g('tech_time')}).join('  '));
const ed=async(n,v,key)=>{ await p.locator(`[data-test-id="shopcoach_plan_line_${n}_hours"]`).click(); await p.waitForTimeout(500); const a=await act(); await p.keyboard.press('Control+A'); await p.keyboard.type(v); if(key) await p.keyboard.press(key); await p.waitForTimeout(2200); return a; };




await ed(3,'5.25',null); await p.goBack().catch(()=>{}); await p.waitForTimeout(2500); console.log('Back',p.url().slice(-70),await dlg()); await sh('back'); await p.goForward().catch(()=>{}); await p.waitForTimeout(4500); console.log('Forward',p.url().slice(-70),await H()); await sh('fwd'); process.exit(0)
