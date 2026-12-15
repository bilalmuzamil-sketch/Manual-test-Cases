// FM - Pric/Category: look only (Rule 146 amended): how staging (Tiered Pricing deployed 11 Dec 2026) draws Settings › Pricing and the
// Categories list, as reference for PO questions 1-4 and 6. Nothing is created or changed. Never an expected result (Rule 57).
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const OUT='/home/user/Manual-test-Cases/build/founder-mode/price-category/staging-look-2026-12-15';
const LOC='b3c8c820-f815-4cf1-8938-10956c5ee71a';
const b = await bootOrigin({ app:'https://app.staging.shopview.com', apiHost:'api.staging.shopview.com', ssoFile:'/tmp/qa-cookies/lead-sso.txt', route:'/administration/pricing' });
const { page } = b; const log={ when:new Date().toISOString(), shots:[], writes:[] };
page.on('request', r => { if (r.url().includes('api.staging') && !['GET','OPTIONS'].includes(r.method()) && !/change-location|recent-entities|analytics|telemetry/.test(r.url())) log.writes.push(r.method()+' '+r.url()); });
log.build = (( await (await fetch('https://app.staging.shopview.com/')).text()).match(/app-version" content="([^"]+)/)||[])[1];
await page.evaluate(async (LOC) => { await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({workplace_id:LOC,workplace_timezone:'America/Edmonton'})}); localStorage.setItem('location', JSON.stringify(LOC)); }, LOC);
async function shot(name, note){ await page.waitForTimeout(2500); await page.screenshot({ path:`${OUT}/${name}.png` }); const t=await page.locator('body').innerText(); fs.writeFileSync(`${OUT}/${name}.txt`, t); log.shots.push({name, note, url:page.url()}); return t; }
await page.goto('https://app.staging.shopview.com/administration/pricing', { waitUntil:'domcontentloaded' }); await page.waitForTimeout(8000);
let t = await shot('02-pricing-opens', 'Settings › Pricing as it opens');
for (const tab of ['Matrices','Fixed Rules','Tiers']) {
  await page.getByText(new RegExp('^\\s*'+tab+'( \\(\\d+\\))?\\s*$')).first().click({timeout:8000}).catch(e=>console.log('tab click fail',tab));
  await shot('03-tab-'+tab.replace(' ','-').toLowerCase(), 'tab '+tab);
}
// shared search: type on Matrices, look at Fixed Rules
const mt = page.getByRole('tab', { name: /^Matrices/ }).first(); if (await mt.count()) await mt.click(); await page.waitForTimeout(2500);
const search = page.locator('input[type=search], input[placeholder*="Search" i]').first();
if (await search.count()) { await search.fill('Brake'); await shot('04-matrices-search-brake', 'Matrices tab, search "Brake"');
  const fr = page.getByRole('tab', { name: /^Fixed Rules/ }).first(); if (await fr.count()) await fr.click(); else await page.getByText(/^\s*Fixed Rules/).first().click().catch(()=>{});
  await shot('05-fixed-rules-after-matrices-search', 'Fixed Rules tab after typing "Brake" on Matrices'); }
// Fixed Rules: header click (sort) is a read-only action
const fr2 = page.getByRole('tab', { name: /^Fixed Rules/ }).first(); if (await fr2.count()) await fr2.click(); await page.waitForTimeout(2500);
const s2 = page.locator('input[type=search], input[placeholder*="Search" i]').first(); if (await s2.count()) { await s2.fill(''); }
await shot('06-fixed-rules-clean', 'Fixed Rules tab, search cleared');
const hdr = page.locator('th').filter({ hasText: /Part/i }).first();
if (await hdr.count()) { await hdr.click(); await shot('07-fixed-rules-part-header-click', 'clicked the Part number header');
  const tt = page.getByRole('tab', { name: /^Tiers/ }).first(); if (await tt.count()) { await tt.click(); await page.waitForTimeout(2000); await fr2.click(); await shot('08-fixed-rules-after-tiers-and-back', 'Tiers tab and back to Fixed Rules'); } }
// Categories list
await page.goto('https://app.staging.shopview.com/administration/categories', { waitUntil:'domcontentloaded' }); await page.waitForTimeout(8000);
await shot('09-categories', 'Settings › Categories');
fs.writeFileSync(`${OUT}/look-log.json`, JSON.stringify(log, null, 1)); console.log(JSON.stringify({build:log.build, shots:log.shots.map(s=>s.name+' '+s.url.replace('https://app.staging.shopview.com','')), writes:log.writes}, null, 1));
process.exit(0);
