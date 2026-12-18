import {start,EV} from './lib.mjs';
const s=await start(); const p=s.page;
await p.goto('https://app.staging.shopview.com/customers/9a4cea63-ad6e-45c4-8f38-188546917ab5',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
console.log(p.url()); console.log((await s.ids()).filter(x=>/tab|link_/.test(x)).join(' | '));
const t=await p.$('[data-test-id*="invoices"]'); if(t){await t.click(); await p.waitForTimeout(5000);} console.log(p.url());
console.log((await s.ids()).filter(x=>/checkbox|button|credit|row/.test(x)&&!/nav|clock|module|notif|profile/.test(x)).slice(0,80).join(' | '));
await p.screenshot({path:EV+'/x2.png'}); await s.close();
