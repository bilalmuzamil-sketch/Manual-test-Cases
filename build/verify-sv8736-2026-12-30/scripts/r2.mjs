import {sess,S,read,n} from './lib.mjs'; const e=process.argv[2]; const only=(process.argv[3]||'').split(',').filter(Boolean);
const s=await sess(e); const D=S(e),p=s.page;
for(const [k,d] of Object.entries(D.wo)){ if(only.length&&!only.includes(k)) continue;
 await s.go(`/workorders/${d.o}/part-requests`); await p.waitForSelector('[data-test-id="button_part_request_action"]',{timeout:15000}).catch(()=>{});
 const bb=await p.locator('[data-test-id="button_part_request_action"]').first().boundingBox(); await p.mouse.click(bb.x+bb.width/2,bb.y+bb.height/2);
 await p.waitForSelector('[data-test-id^="button_receive_select_all_"]',{timeout:15000}).catch(()=>{}); await p.waitForTimeout(700);
 await p.locator('[data-test-id^="button_receive_select_all_"]').first().click(); await p.waitForTimeout(900);
 const r=await read(p,'^currency_text_(row_total|card_)|^input_(tax)_'); const g=t=>r.find(x=>x[0]===t)?.[1]; const L=r.filter(x=>/row_total/.test(x[0])).map(x=>n(x[1])); const sum=L.reduce((a,b)=>a+b,0).toFixed(2);
 const sub=g('currency_text_card_subtotal'), list=Number(d.po[0][2]).toFixed(2);
 console.log(k,d.po[0][1],'list',list,'| window subtotal',sub,'lines',sum,'tax',g('input_tax'),'total',g('currency_text_card_footer_total'),'header',g('currency_text_card_total'), n(sub).toFixed(2)===sum&&sum===list?'OK':'DIFFERS');
}
// list on screen
await s.go('/parts/orders'); await p.waitForTimeout(2500);
const rows=await p.evaluate(()=>[...document.querySelectorAll('tbody tr')].map(t=>t.innerText.replace(/\s+/g,' ')).filter(t=>/S\S*-(198[5-9]\d|23[2-9]\d)/.test(t)));
console.log(rows.join('\n')); await p.screenshot({path:`/tmp/sv8736/list-${e}.png`});
await s.close();
