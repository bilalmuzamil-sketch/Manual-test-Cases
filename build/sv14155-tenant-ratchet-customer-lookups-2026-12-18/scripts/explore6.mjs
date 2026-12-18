import {start,EV} from './lib.mjs';
const s=await start('/tmp/qa14155',{width:1600,height:1100}); const p=s.page;
await p.goto('https://app.staging.shopview.com/reports/batch-transactions',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000);
console.log((await s.ids()).filter(x=>!/table_cell|clocked|nav_link|module_|notif|profile|clock_in|search_trigger|skip/.test(x)).slice(0,80).join(' | '));
await p.screenshot({path:EV+'/x6.png'}); await s.close();
