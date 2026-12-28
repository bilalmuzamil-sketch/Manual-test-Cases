// 80-inboxlook — can a public throw-away inbox be opened and read from here (no sign-in, no CAPTCHA)? Looks only; run before a new shop is registered (10006205, 10008407).
import { test } from '../../../bill-to/e2e/fixtures/test.js';
test('inbox look', async ({ s }) => { test.setTimeout(160000); const box = process.env.BOX || 'tpnslook1';
  const ctx = await s.browser.newContext({ viewport: { width: 1400, height: 900 }, ignoreHTTPSErrors: true }); const p = await ctx.newPage(); p.setDefaultTimeout(15000);
  for (const [n, u] of [['mailinator', `https://www.mailinator.com/v4/public/inboxes.jsp?to=${box}`], ['maildrop', `https://maildrop.cc/inbox/?mailbox=${box}`]]) { const r = await p.goto(u, { waitUntil: 'domcontentloaded' }).catch((e) => { console.log(n, 'GOTO', String(e).slice(0, 200)); return null; }); await p.waitForTimeout(9000); await p.screenshot({ path: `/tmp/claude-0/tpns/look-${n}.png` });
    console.log(n, r?.status(), p.url().slice(0, 80)); for (const f of p.frames()) console.log('  FRAME', f.name(), f.url().slice(0, 80), (await f.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 400)); }
  await ctx.close(); });
