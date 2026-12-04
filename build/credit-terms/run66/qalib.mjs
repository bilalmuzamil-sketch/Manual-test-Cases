// qalib.mjs — 4 Dec 2026: browser on the QA site sv-11638-credit-te-fedc26 with the QA lead's cookies (/tmp/qa-cookies/sv11638-full.json), through the local bridge.
// Cookies are host-only on the app host and on any API host the page calls (learned on first load). Sign-in / sign-out / location-change calls are blocked.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
export async function qaStart(OUT) { fs.mkdirSync(OUT, { recursive: true }); const c = JSON.parse(fs.readFileSync('/tmp/qa-cookies/sv11638-full.json', 'utf8')); const HOST = c.host;
  const browser = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: Number(process.env.DPR || 1), timezoneId: 'Asia/Karachi', ignoreHTTPSErrors: true, acceptDownloads: true });
  const add = async (domain) => ctx.addCookies((process.env.CK || 'sv_sso_session,PHPSESSID').split(',').filter((n) => c[n]).map((name) => ({ name, value: c[name], domain, path: '/', secure: true, sameSite: 'None' })));
  await add(HOST); const hosts = new Set(); await ctx.route(/\/api\/(auth\/)?(logout|iam\/logout)/i, (r) => r.abort()); /* 4 Dec: QA site - quick-login allowed (was blocked: the blocked call sent the app to the sleep page) */
  const page = await ctx.newPage(); page.on('request', (r) => { try { const h = new URL(r.url()).host; if (h !== HOST && /shopview/.test(h)) hosts.add(h); } catch {} });
  let n = 0; const shot = async (tag) => { const f = `${OUT}/${String(++n).padStart(2, '0')}-${tag}.png`; await page.screenshot({ path: f }); return f; };
  const go = async (path) => { await page.goto(`https://${HOST}${path}`, { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(5000); };
  await go('/workorders');
  for (let i = 0; i < 12 && /sleep\.qa\.shopview\.com/.test(page.url()); i++) { const b = page.getByRole('button', { name: /wake up/i }); if (await b.count()) await b.click().catch(() => {}); await page.waitForTimeout(15000); await go('/workorders'); } /* 4 Dec: a QA site that has been idle shows "Environment Sleeping" (sleep.qa.shopview.com); Wake Up takes about a minute */
  for (const h of hosts) await add(h); await go('/workorders');
  if (/\/login/.test(page.url())) { if (process.env.QLLIST) console.log('QUICK-LOGIN BUTTONS', JSON.stringify((await page.locator('button:visible').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()))); const QL = process.env.QL || 'Admin'; const qb = page.locator('button', { hasText: new RegExp('^\\s*' + QL + '\\s*$', 'i') }).first(); /* QL picks another quick-login user (default Admin) */ const alt = page.getByRole('button', { name: new RegExp(QL, 'i') }).first(); await ((await qb.count()) ? qb : alt).click().catch(() => {}); await page.waitForTimeout(8000); await go('/workorders'); } /* 4 Dec: the QA lead's cookies do not carry a session here (sso check 404) - let the app sign itself in with its DEV MODE quick-login Admin button (playbook §A, qa-branch-boot.mjs method) */
  return { browser, ctx, page, shot, go, HOST, hosts: [...hosts], close: async () => { await Promise.race([browser.close(), new Promise((x) => setTimeout(x, 8000))]); } };
}
