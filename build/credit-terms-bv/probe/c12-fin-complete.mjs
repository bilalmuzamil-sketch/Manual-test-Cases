// Read only: find a complete work order through the list the Work Orders page itself loads.
import { start, BR } from './lib.mjs';
const OUT = 'c12'; const { page, step, r } = await start(OUT, '/workorders');
const urls = []; page.on('request', q => { if (/work-?orders/i.test(q.url()) && q.url().includes('api.qa')) urls.push(q.url()); });
await page.reload(); await page.waitForTimeout(5000); console.log('URLS', JSON.stringify([...new Set(urls)].map(u => u.replace(/https:\/\/[^/]+/, '<api>')).slice(0, 8)));
let w0 = null;
const base = [...new Set(urls)].find(u => u.includes('/api/work-orders?pagination'));
await step('q', async () => { const u = base.replace(/filters%5B0%5D%5Bvalue%5D=approved/, 'filters%5B0%5D%5Bvalue%5D=complete').replace(/&filters%5B1%5D[^&]*&filters%5B1%5D[^&]*&filters%5B2%5D[^&]*&filters%5B2%5D[^&]*/, '');
  const res = await page.request.get(u); const j = await res.json(); const rows = j.data.work_orders;
  console.log('KEYS', JSON.stringify(Object.keys(j.data)).slice(0, 200)); const L = Array.isArray(rows) ? rows : []; console.log('N', L.length);
  w0 = L.find(w => w.number === 'S36781-19486'); console.log('ID', w0 && (w0.id || w0.uuid)); for (const w of L.slice(0, 0)) console.log('WO', JSON.stringify(Object.fromEntries(Object.entries(w).filter(([k, v]) => /number|status|company|customer/i.test(k) && typeof v !== 'object'))).slice(0, 250)); });
if (w0) { await page.goto(`https://${BR}.qa.shopview.com/workorders/${w0.id || w0.uuid}/finance`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
  const fs = await import('fs'); fs.mkdirSync('c12', { recursive: true }); fs.writeFileSync('c12/wo-finance-complete.txt', page.url() + '\n' + await page.locator('body').innerText()); await page.screenshot({ path: 'c12/wo-finance-complete.png' });
  console.log('FINBTN', JSON.stringify(await page.locator('main button:visible').allInnerTexts())); console.log('FINLABELS', JSON.stringify(await page.locator('main .q-field__label').allInnerTexts())); }
await r.browser.close();
