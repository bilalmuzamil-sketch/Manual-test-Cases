import { boot, uiLocation } from './boot.mjs';
const WO='0cc5d8de-ffdf-465b-b483-d1502d7f7643';
const { browser, page, reqs } = await boot({ route: '/' });
await uiLocation(page, 'Staging Lethbridge - 4310');
page.on('response', async r => { if (/staff|technician/i.test(r.url()) && r.request().method()==='GET') console.log('GET', r.url().split('.com')[1].slice(0,200)); });
await page.goto(`https://app.staging.shopview.com/workorders/${WO}/lines`); await page.waitForTimeout(9000);
await page.click('[data-test-id="select_lead_technician"]', { force: true }); await page.waitForTimeout(2000);
const seen = new Set();
for (let i=0;i<120;i++){ const t = await page.evaluate(() => { const m=[...document.querySelectorAll('.q-menu')].pop(); const sc=m; const txt=[...m.querySelectorAll('.q-item')].map(x=>x.innerText.replace('check','').trim()); sc.scrollTop+=200; return txt; }); t.forEach(x=>seen.add(x)); await page.waitForTimeout(150);}
console.log(seen.size, [...seen].filter(x=>/WSR|^Z|^W/.test(x)).join(' ; '));
await browser.close();
