import {start,EV,custTab,txIdByNumber} from './lib.mjs';
const s=await start(); const p=s.page;
await custTab(s,'deposits'); console.log('DEPOSITS',(await s.ids()).filter(x=>/8eac9378|deposit/.test(x)&&!/nav/.test(x)).join(' | '));
console.log((await p.$eval('main',e=>e.innerText).catch(()=>'')).replace(/\s+/g,' ').slice(0,600));
await custTab(s,'invoices'); const id=await txIdByNumber(s,'S2-46090'); await p.click(`[data-test-id="button_row_actions_${id}"]`); await p.waitForTimeout(1200);
console.log('menu',(await p.locator('.q-menu').allInnerTexts()).join(' / ').replace(/\s+/g,' '));
console.log('menu ids',(await s.ids()).filter(x=>/menu_item|action/.test(x)).join(' | '));
await s.close();
