import {boot} from './a.mjs'; import {BASE,EV} from './lib.mjs';
const [,,wp,wo]=process.argv; const s=await boot(wp); const p=s.page;
await p.goto(`${BASE}/workorders/${wo}/finance`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000);
await p.click('[data-test-id="button_send_email"]'); await p.waitForTimeout(3000);
console.log('dlg',(await p.evaluate(()=>{const d=document.querySelector('.q-dialog');return d?d.innerText:'none'})).replace(/\s+/g,' ').slice(0,1500));
console.log((await s.ids()).filter(x=>/dialog|email|send|portal|approv|contact|check|toggle|radio/i.test(x)).join(' | '));
await p.screenshot({path:EV+'/stg-send-dialog.png'}); await s.close();
