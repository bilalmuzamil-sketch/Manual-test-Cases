import {sess,S} from './lib.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const e=process.argv[2]; const s=await sess(e,{vp:{width:1360,height:1150},dpr:2}); const D=S(e),p=s.page,O='/tmp/sv8736/raw/'; const tid=t=>({sel:`[data-test-id="${t}"]`});
const tight=(sel,nth=0)=>({sel,nth});
console.log(JSON.stringify(await s.marker()));
for(const k of process.argv[3].split(',')){ const d=D.wo[k],id=d.po[0][0];
 await s.go(`/order/${id}?receive=1&workOrderId=${d.o}&returnTo=Orders`); await p.waitForSelector(`[data-test-id="currency_text_subtotal_${id}"]`); await p.waitForTimeout(900);
 await p.evaluate(t=>document.querySelector(t).scrollIntoView({block:'end'}),'.parts-tbl'); await p.mouse.move(5,600); await p.waitForTimeout(500);
 const lt=await p.evaluate(()=>[...document.querySelectorAll('[data-test-id^="currency_text_line_total_"]')].map(x=>x.dataset.testId));
 const m={sub:tid(`currency_text_subtotal_${id}`),tot:tid(`currency_text_total_${id}`),tbl:{sel:'.parts-tbl'},vend:{sel:'.vb-title'},title:{text:/^Purchase Order S/},block:{sel:'.vendor-block'},box:{sel:'.parts-box'}}; lt.forEach((t,i)=>m['l'+i]=tid(t));
 await shotWithRects(p,O+`recv-${k}-${e}.png`,m,2);
 await s.go('/parts/orders'); await p.waitForTimeout(1800); const g=p.locator('button').filter({hasText:/^Got it$/}); if(await g.count()) await g.first().click(); await p.waitForTimeout(400);
 await p.locator('button').filter({hasText:/Search$/}).last().click(); await p.waitForTimeout(500); await p.keyboard.type(d.po[0][1].split('-')[1],{delay:40}); await p.waitForTimeout(2500); await p.mouse.move(700,1000); await p.waitForTimeout(500);
 const row=`tr:has(a[href*="${id}"])`; const o=await shotWithRects(p,O+`list-${k}-${e}.png`,{price:{sel:row+' td:nth-last-child(3) *'},cell:{sel:row+' td:nth-last-child(3)'},row:{sel:row},thead:{sel:'thead'},table:{sel:'.q-table__container'}},2); console.log(k,o);
 await s.go(`/workorders/${d.o}/part-requests`); await p.waitForSelector('[data-test-id="button_part_request_action"]');
 const bb=await p.locator('[data-test-id="button_part_request_action"]').first().boundingBox(); await p.mouse.click(bb.x+bb.width/2,bb.y+bb.height/2); await p.waitForSelector('[data-test-id^="button_receive_select_all_"]'); await p.waitForTimeout(700); await p.locator('[data-test-id^="button_receive_select_all_"]').first().click(); await p.mouse.move(5,1100); await p.waitForTimeout(1300);
 await shotWithRects(p,O+`win-${k}-${e}.png`,{sub:{sel:'[data-test-id^="currency_text_card_subtotal_"]'},tot:{sel:'[data-test-id^="currency_text_card_footer_total_"]'},l0:{sel:'[data-test-id^="currency_text_row_total_"]'},dlg:{sel:'.q-dialog .q-card'},card:{sel:'[data-test-id^="card_receive_vendor_"]'},panel:{sel:'[data-test-id^="panel_receive_parts_"]'}},2);
}
await s.close();
