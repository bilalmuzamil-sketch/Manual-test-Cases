// Undo (QA lead 15 Dec 2026): delete the line we added to S2-37426, the way the app does it, and record the request.
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const OUT='/home/user/Manual-test-Cases/build/tiered-pricing/staging-records-2026-12-14';
const LOC='b3c8c820-f815-4cf1-8938-10956c5ee71a', WO='af0d3c2a-3879-444e-931a-cc4116d3ff6d';
const b = await bootOrigin({ app:'https://app.staging.shopview.com', apiHost:'api.staging.shopview.com', ssoFile:'/tmp/qa-cookies/lead-sso.txt', route:'/workorders' });
const { page } = b; const reqs=[];
page.on('request', r => { if (r.url().includes('api.staging') && r.method()!=='GET') reqs.push({m:r.method(), url:r.url().replace(/https:\/\/api\.staging\.shopview\.com/,''), body:(r.postData()||'').slice(0,400)}); });
await page.evaluate(async (LOC) => { await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({workplace_id:LOC,workplace_timezone:'America/Edmonton'})}); localStorage.setItem('location', JSON.stringify(LOC)); }, LOC);
await page.goto(`https://app.staging.shopview.com/workorders/${WO}`, { waitUntil:'domcontentloaded' }); await page.waitForTimeout(9000);
await page.screenshot({ path:`${OUT}/u1-wo.png`, fullPage:true });
fs.writeFileSync(`${OUT}/u1-wo.txt`, await page.locator('body').innerText());
if (process.env.GO) {
  const row = page.getByText('Engine oil and filter change').first(); await row.scrollIntoViewIfNeeded();
  const box = page.locator('*:has(> *:text("Engine oil and filter change"))').first();
  // open the line's own menu: the more_vert icon nearest the line name
  const menus = page.getByText('more_vert', { exact:true });
  const n = await menus.count(); console.log('more_vert count', n);
  await menus.nth(Number(process.env.IDX||0)).click(); await page.waitForTimeout(1500);
  await page.screenshot({ path:`${OUT}/u2-menu.png` });
  const mt = await page.locator('.q-menu').last().innerText().catch(()=>''); console.log('menu:', mt.replace(/\n/g,' | '));
  if (process.env.DEL) {
    await page.locator('.q-menu .q-item').filter({ hasText: /^\s*Delete line\s*$/i }).first().click(); await page.waitForTimeout(1500);
    await page.screenshot({ path:`${OUT}/u3-confirm.png` });
    const dt = await page.locator('.q-dialog').last().innerText().catch(()=>''); console.log('dialog:', dt.replace(/\n/g,' | '));
    await page.locator('.q-dialog').last().getByRole('button', { name: /^(Delete|Yes|Confirm)/i }).first().click(); await page.waitForTimeout(4000);
    await page.screenshot({ path:`${OUT}/u4-after.png`, fullPage:true });
  }
}
fs.writeFileSync(`${OUT}/undo-ui-requests.json`, JSON.stringify(reqs.filter(r=>!/change-location/.test(r.url)),null,1));
process.exit(0);
