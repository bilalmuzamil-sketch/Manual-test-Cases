// FM - Sales by Technician INV-02..INV-06: "before" pictures on staging before the feature is deployed there (Rule 149, Rule 151 amendment).
// Same user (DEV MODE Admin quick-login), same location, light mode, browser time zone America/Edmonton, 1600 px wide, last month.
// No secrets here: the cookie is read from /tmp at run time.
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const OUT = '/home/user/Manual-test-Cases/build/technician-production/staging-before-2026-12-14';
const ONLY = process.env.ONLY ? process.env.ONLY.split(',') : null;
const REPORTS = [['INV-02','Technician Efficiency'],['INV-03','Sales By Customer'],['INV-04','Technician Utilization'],['INV-05','Sales By Representative'],['INV-06','Timesheet Activities']].filter(r => !ONLY || ONLY.includes(r[0]));
const b = await bootOrigin({ app:'https://app.staging.shopview.com', apiHost:'api.staging.shopview.com', ssoFile:'/tmp/qa-cookies/lead-sso.txt', route:'/reports' });
const { page, ctx } = b;
const log = { build: null, when_utc: new Date().toISOString(), user: null, location: null, browser_tz: Intl.DateTimeFormat().resolvedOptions().timeZone, reports: [] };
const html = await (await fetch('https://app.staging.shopview.com/')).text(); log.build = (html.match(/app-version" content="([^"]+)/)||[])[1];
// switch to Staging Heavy Duty - 9919 the way the app's own location switcher does
const loc = await page.evaluate(async () => { const r = await fetch('https://api.staging.shopview.com/api/iam/change-location', { method:'POST', credentials:'include', headers:{'Content-Type':'application/json','Accept':'application/json'}, body: JSON.stringify({ workplace_id:'b3c8c820-f815-4cf1-8938-10956c5ee71a', workplace_timezone:'America/Edmonton' }) }); return r.status; });
console.log('change-location', loc);
await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
const resp = [];
page.on('response', async r => { const u = r.url(); if (u.includes('api.staging') && /report|punch|sales|technician/i.test(u) && r.request().method()==='GET') { try { resp.push({ url: u.replace('https://api.staging.shopview.com',''), status: r.status(), body: await r.text() }); } catch {} } });
for (const [key, name] of REPORTS) {
  let dateSet = false, attempt = 0, okLoc = false;
  for (attempt = 1; attempt <= 15; attempt++) {
    resp.length = 0;
    // other sessions share this staging admin and switch its location: set it again right before every picture
    await page.evaluate(async () => { await fetch('https://api.staging.shopview.com/api/iam/change-location', { method:'POST', credentials:'include', headers:{'Content-Type':'application/json','Accept':'application/json'}, body: JSON.stringify({ workplace_id:'b3c8c820-f815-4cf1-8938-10956c5ee71a', workplace_timezone:'America/Edmonton' }) }); });
    // the app reads the location from localStorage 'location' (proven 14 Dec 2026), so set it too
    await page.evaluate(() => localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')));
    if (process.env.DIRECT && key === 'INV-06') { await page.goto('https://app.staging.shopview.com/reports/punch-clock-activities?range=last_month', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000); }
    else { await page.goto('https://app.staging.shopview.com/reports', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
    await page.getByText(name, { exact: true }).first().click(); await page.waitForTimeout(6000); }
    dateSet = false;
    if (!(process.env.DIRECT && key === 'INV-06')) try {
      const chip = page.locator('button, [role=button], .q-btn, .q-chip').filter({ hasText: /Date( Range)?:/ }).first();
      await chip.click({ timeout: 10000 }); await page.waitForTimeout(1500);
      await page.getByText(/^\s*Last month\s*$/i).first().click({ timeout: 10000 }); await page.waitForTimeout(800);
      await page.keyboard.press('Escape').catch(()=>{});
    } catch (e) { await page.keyboard.press('Escape').catch(()=>{}); }
    await page.waitForTimeout(process.env.DIRECT ? 2500 : 7000);
    const t0 = await page.locator('body').innerText();
    dateSet = /Date( Range)?:\s*Last month/i.test(t0);
    okLoc = t0.includes('Staging Heavy Duty - 9919');
    console.log(key, 'attempt', attempt, 'location ok', okLoc, 'date last month', dateSet);
    if (okLoc && dateSet) break;
  }
  for (let i = 0; i < 30; i++) { const c = page.getByText('Close', { exact: true }).first(); if (!(await c.isVisible().catch(()=>false))) break; await c.click().catch(()=>{}); await page.waitForTimeout(200); }
  const txt = await page.locator('body').innerText();
  const file = `${key}-before-${name.replace(/\s+/g,'-')}.png`;
  await page.screenshot({ path: `${OUT}/${file}`, fullPage: true });
  // every row: scroll the table's own scroll box page by page
  const parts = [];
  const h = await page.evaluateHandle(() => { let best=null, bh=0; for (const el of document.querySelectorAll('*')) { const cs=getComputedStyle(el); if ((cs.overflowY==='auto'||cs.overflowY==='scroll') && el.scrollHeight>el.clientHeight+20 && el.clientHeight>200 && el.scrollHeight>bh) { best=el; bh=el.scrollHeight; } } return best; });
  if (await h.evaluate(e => !!e)) {
    const [sh, ch] = await h.evaluate(e => [e.scrollHeight, e.clientHeight]);
    let n = 0;
    for (let y = 0; y < sh && n < 60; y += Math.max(200, ch - 120), n++) {
      await h.evaluate((e, y) => { e.scrollTop = y; }, y); await page.waitForTimeout(900);
      const f = `${key}-before-${name.replace(/\s+/g,'-')}-part${String(n+1).padStart(2,'0')}.png`;
      await page.screenshot({ path: `${OUT}/${f}` }); parts.push(f);
    }
    await h.evaluate(e => { e.scrollTop = 0; });
  }
  // the report's own CSV export, when it has one
  let csv = null;
  try {
    await page.locator('button').filter({ has: page.locator('i, svg') }).filter({ hasText: /^$|more_horiz|⋯/ }).first();
    const more = page.locator('[aria-label*="more" i], button:has-text("more_horiz"), button:has-text("more_vert")').first();
    await more.click({ timeout: 8000 }); await page.waitForTimeout(1000);
    const item = page.getByText(/CSV/).first();
    const [dl] = await Promise.all([page.waitForEvent('download', { timeout: 30000 }), item.click({ timeout: 8000 })]);
    csv = `${key}-before-${name.replace(/\s+/g,'-')}.csv`; await dl.saveAs(`${OUT}/${csv}`);
  } catch (e) { await page.keyboard.press('Escape').catch(()=>{}); }
  const tAfter = await page.locator('body').innerText();
  const locAfter = tAfter.includes('Staging Heavy Duty - 9919');
  fs.writeFileSync(`${OUT}/${key}-before-api.json`, JSON.stringify(resp.slice(-6), null, 1));
  log.reports.push({ key, name, attempts: attempt, location_ok_after_capture: locAfter, location_ok_at_capture: okLoc, file, parts, csv, url: page.url(), date_set_to_last_month: dateSet, shows_last_month: /Date( Range)?:\s*Last month/i.test(txt), header_location: (txt.match(/Staging Heavy Duty - 9919|ZZAUTOTEST[^\n]*/)||[])[0] || null, error_popups_left: (txt.match(/Oooops/g)||[]).length, text_head: txt.slice(0, 600) });
  console.log(key, name, 'dateSet', dateSet, 'parts', parts.length, 'csv', csv, page.url());
}
log.user = await page.evaluate(() => { try { const u = JSON.parse(localStorage.getItem('user')||'null'); return [u?.data?.first_name, u?.data?.last_name, u?.data?.email].filter(Boolean).join(' '); } catch { return null; } });
log.location = await page.evaluate(() => { try { return localStorage.getItem('workplace') || localStorage.getItem('selectedWorkplace'); } catch { return null; } });
fs.writeFileSync(`${OUT}/before-run${ONLY ? '-' + ONLY.join('-') : ''}.json`, JSON.stringify(log, null, 1));
await b.browser.close();
