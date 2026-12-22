import {boot} from './a.mjs'; import {BASE,EV} from './lib.mjs';
const s=await boot('555206ea-2a33-4ca1-a29a-5431b0f7648c'); const p=s.page;
await p.goto(BASE+'/administration/pricing',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
const r=await p.evaluate(()=>[...document.querySelectorAll('[data-test-id^="button_delete_matrix_"],[data-test-id^="button_edit_matrix_"]')].map(b=>({id:b.getAttribute('data-test-id').slice(0,40),dis:b.disabled||b.getAttribute('aria-disabled')==='true'||b.classList.contains('disabled'),row:b.closest('tr')?.innerText.replace(/\s+/g,' ').slice(0,30)})).filter(x=>/Default/.test(x.row)));
console.log(JSON.stringify(r));
const d=p.locator('[data-test-id="button_delete_matrix_2887b376-948f-4101-b088-d6cd1674c358"]'); await d.hover({force:true}); await p.waitForTimeout(1200); console.log('tooltip',JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.q-tooltip')].map(e=>e.innerText).join('|'))));
await p.screenshot({path:EV+'/prod-item6-default-delete-button.png'}); await s.close();
