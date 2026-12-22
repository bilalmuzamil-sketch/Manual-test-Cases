import {boot} from './a.mjs'; import {BASE,EV} from './lib.mjs';
const [,,wp,wo,tag]=process.argv; const s=await boot(wp); const p=s.page;
await p.goto(`${BASE}/workorders/${wo}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000);
await p.keyboard.press('Escape'); await p.locator('[data-test-id="button_send_to_portal"]').dispatchEvent('click'); await p.waitForTimeout(3000);
console.log('dlg',(await p.evaluate(()=>{const d=document.querySelector('.q-dialog');return d?d.innerText:'none'})).replace(/\s+/g,' ').slice(0,500));
await p.screenshot({path:EV+`/${tag}-send-to-portal-dialog.png`});
await p.locator('[data-test-id="button_confirm_dialog"]').dispatchEvent('click'); await p.waitForTimeout(6000);
console.log('log',s.log.filter(x=>/approval/.test(x)).join(' ; ')); await s.close();
