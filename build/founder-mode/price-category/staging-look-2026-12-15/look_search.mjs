// FM - Pric/Category Q4 reference (look only): does a search typed on Matrices also filter Fixed Rules on staging?
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const OUT='/home/user/Manual-test-Cases/build/founder-mode/price-category/staging-look-2026-12-15', LOC='b3c8c820-f815-4cf1-8938-10956c5ee71a';
const b = await bootOrigin({ app:'https://app.staging.shopview.com', apiHost:'api.staging.shopview.com', ssoFile:'/tmp/qa-cookies/lead-sso.txt', route:'/administration/pricing' });
const { page } = b; const writes=[];
page.on('request', r => { if (r.url().includes('api.staging') && !['GET','OPTIONS'].includes(r.method()) && !/change-location|recent-entities/.test(r.url())) writes.push(r.method()+' '+r.url()); });
await page.evaluate(async (LOC) => { await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({workplace_id:LOC,workplace_timezone:'America/Edmonton'})}); localStorage.setItem('location', JSON.stringify(LOC)); }, LOC);
await page.goto('https://app.staging.shopview.com/administration/pricing?tab=matrices', { waitUntil:'domcontentloaded' }); await page.waitForTimeout(8000);
await page.getByText(/^\s*Matrices\s*\(\d+\)\s*$/).first().click().catch(e=>console.log('matrices click', e.message.slice(0,80))); await page.waitForTimeout(3000);
await page.screenshot({ path:`${OUT}/10-matrices-tab.png` }); fs.writeFileSync(`${OUT}/10-matrices-tab.txt`, await page.locator('body').innerText());
const openSearch = async () => { const s = page.locator('input[type=search], input[placeholder*="Search" i], input[aria-label*="Search" i]').filter({ hasNot: page.locator('[placeholder*="customers"]') });
  let inp = page.locator('main input, .q-page input').first(); if (!(await inp.isVisible().catch(()=>false))) { await page.getByText(/^\s*Search\s*$/).last().click().catch(()=>{}); await page.waitForTimeout(800); inp = page.locator('main input, .q-page input').first(); } return inp; };
let inp = await openSearch(); await inp.fill('Brake'); await page.waitForTimeout(3000);
await page.screenshot({ path:`${OUT}/11-matrices-search-brake.png` }); fs.writeFileSync(`${OUT}/11-matrices-search-brake.txt`, await page.locator('body').innerText());
await page.getByText(/^\s*Fixed Rules\s*\(\d+\)\s*$/).first().click(); await page.waitForTimeout(3500);
await page.screenshot({ path:`${OUT}/12-fixed-rules-after-matrices-search.png` }); fs.writeFileSync(`${OUT}/12-fixed-rules-after-matrices-search.txt`, await page.locator('body').innerText());
console.log(JSON.stringify({url:page.url(), writes}));
process.exit(0);
