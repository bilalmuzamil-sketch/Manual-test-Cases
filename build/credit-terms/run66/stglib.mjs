// stglib.mjs — 7 Dec 2026: Credit Terms on STAGING (app.staging.shopview.com) with the QA lead's own session (cookies in /tmp/qa-cookies/staging-full.json, chmod 600,
// never committed). This is HIS session on a shared environment: sign-in, sign-out and change-location calls are refused inside the browser (a fresh sign-in or a
// location switch would change his session). Same shape as qalib.mjs: { page, HOST, API, shot, call, close }.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
export async function stgStart(OUT) { fs.mkdirSync(OUT, { recursive: true }); const c = JSON.parse(fs.readFileSync('/tmp/qa-cookies/staging-full.json', 'utf8')); const HOST = 'app.staging.shopview.com', API = 'api.staging.shopview.com';
  const browser = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
  const ctx = await browser.newContext({ viewport: { width: Number(process.env.VW || 1440), height: Number(process.env.VH || 900) }, deviceScaleFactor: Number(process.env.DPR || 1), timezoneId: process.env.TZID || 'Asia/Karachi', ignoreHTTPSErrors: true, acceptDownloads: true });
  const ck = []; for (const domain of [HOST, API]) for (const [name, value] of Object.entries(c)) ck.push({ name, value, domain, path: '/', secure: true, sameSite: 'None' }); await ctx.addCookies(ck);
  await ctx.route(/\/api\/(auth\/)?(login|logout|quick-login|iam\/logout|iam\/change-location)\b/i, (r) => r.abort());
  const page = await ctx.newPage(); page.setDefaultTimeout(30000); let n = 0;
  const shot = async (tag) => { const f = `${OUT}/${String(++n).padStart(2, '0')}-${tag}.png`; await page.screenshot({ path: f }); return f; };
  const call = (path, body, method = 'POST') => page.evaluate(async ([u, bd, m]) => { const r = await fetch(u, { method: m, credentials: 'include', headers: { 'content-type': 'application/json', accept: 'application/json' }, body: bd ? JSON.stringify(bd) : undefined }); const t = await r.text(); let j; try { j = JSON.parse(t); } catch { j = t.slice(0, 300); } return { status: r.status, j }; }, [`https://${API}${path}`, body, method]);
  await page.goto(`https://${HOST}/workorders`, { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(6000);
  return { page, HOST, API, shot, call, close: () => browser.close(), signedIn: !/\/login/.test(page.url()) };
}
