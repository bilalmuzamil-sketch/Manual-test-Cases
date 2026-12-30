import {start} from './ql.mjs'; import fs from 'fs'; const s=await start('st',{tag:'S'}); const w=JSON.parse(fs.readFileSync('/tmp/coach/q/st/s.json')).wo;
const id=w['rr_15133_0'].id; const o=await s.tab(id,false); const p=o.p; p.on('request',r=>{ if(r.method()=='POST'&&/api\//.test(r.url())&&!/sentry|datadog/.test(r.url())) console.log('REQ',r.url().replace(/.*\/api/,'/api').slice(0,80),(r.postData()||'').slice(0,250)); }); p.on('response',r=>{ if(/vehicles\/change|change-/.test(r.url())&&r.request().method()=='POST') console.log('RES',r.status()); });
await p.waitForTimeout(1000); await p.locator('[data-test-id="vehicle_card_change_action"]').first().evaluate(e=>e.click()); await p.waitForTimeout(1500);
await p.locator('[data-test-id="change_asset_vehicle_select"]').first().click(); await p.waitForTimeout(500); await p.keyboard.type('ZZ-old95'); await p.waitForTimeout(2500);
const op=p.locator('.q-menu .q-item'); console.log((await op.allInnerTexts()).slice(0,4).map(x=>x.replace(/\n/g,' '))); await op.filter({hasText:/old95/}).first().click(); await p.waitForTimeout(500);
await p.locator('[data-test-id="button_confirm_dialog"]').last().click(); await p.waitForTimeout(3500); await p.screenshot({path:'/tmp/coach/rr/as2.png'});
console.log('dialog left:',await p.locator('.q-dialog').count()); process.exit(0);
