import {begin,O} from './ap.mjs'; const s=await begin('d'); const p=s.page; const L=async t=>{const l=await s.list(); console.log(t,l?JSON.stringify({n:l.n,first:l.first?.slice(0,50),last:l.last?.slice(0,60),more:l.more,top:l.top,h:l.h}):'closed');return l};
await s.wo(); await s.add();
// failed second page
let fail=true; await p.route(/inventory-parts-as-options.*page(%5D|\])=2/,r=>fail?r.fulfill({status:500,contentType:'application/json',body:'{"errors":[{"error":"x"}]}'}):r.continue()); await s.type('ZZ12410'); await s.end(); await L('second page fails:'); await p.screenshot({path:'/tmp/coach/v/t4fail.png'}); fail=false; await p.evaluate(()=>{const m=[...document.querySelectorAll('.part-select__popup')].filter(e=>e.getBoundingClientRect().width).at(-1); m.scrollTop-=2500;}); await p.waitForTimeout(700); await s.end(); await s.end(); await L('  up and down again:'); await p.unroute(/inventory-parts-as-options.*page(%5D|\])=2/);
// late second page after the search has changed
await p.route(/inventory-parts-as-options.*page(%5D|\])=2/,async r=>{await new Promise(x=>setTimeout(x,4000)); r.continue().catch(()=>{})}); await s.type('ZZ12410'); await p.evaluate(()=>{const m=[...document.querySelectorAll('.part-select__popup')].filter(e=>e.getBoundingClientRect().width).at(-1); m.scrollTop=m.scrollHeight;}); await p.waitForTimeout(500); await p.keyboard.press('Control+a'); await p.keyboard.type('ZZLIBO-21',{delay:30}); await p.waitForTimeout(6500); const l=await L('search changed while page 2 loads:'); console.log('  stray rows',l.items.filter(x=>!/ZZLIBO-21/.test(x)).length); await p.unroute(/inventory-parts-as-options.*page(%5D|\])=2/);
// keyboard
await s.type('ZZLIBO-0'); await L('keyboard search:'); await s.type('ZZLIBO'); await p.keyboard.press('ArrowUp'); await p.waitForTimeout(2500); await L('ArrowUp from top:'); 
await s.type('ZZLIBO'); await s.end(); for(let i=0;i<3;i++) await p.keyboard.press('ArrowDown'); await p.waitForTimeout(500); await L('ArrowDown after end:');
// exact match first
await s.type('ZZ12410-210'); await L('exact number:');
// New Part Request window
await p.keyboard.press('Escape'); await p.getByText('More options',{exact:true}).filter({visible:true}).last().click(); await p.waitForTimeout(2000); const inp=p.locator('.q-dialog [data-test-id*="select_part"] input, .q-dialog input[role=combobox]').first(); await inp.click(); await p.keyboard.press('Control+a'); await p.keyboard.type('ZZ12410',{delay:40}); await p.waitForTimeout(3000); await L('New Part Request:'); await s.end(); await s.end(); await L('  end:'); await p.screenshot({path:'/tmp/coach/v/t4dlg.png'});
console.log('errors',s.err); await s.close();
