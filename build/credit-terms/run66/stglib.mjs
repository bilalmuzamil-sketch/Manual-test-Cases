// stglib.mjs — 7 Dec 2026: Credit Terms on STAGING (app.staging.shopview.com) with the QA lead's own session (cookies in /tmp/qa-cookies/staging-full.json, chmod 600,
// never committed). This is HIS session on a shared environment: sign-in, sign-out and change-location calls are refused inside the browser (a fresh sign-in or a
// location switch would change his session). Same shape as qalib.mjs: { page, HOST, API, shot, call, close }.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
export async function stgStart(OUT) { fs.mkdirSync(OUT, { recursive: true }); const c = JSON.parse(fs.readFileSync('/tmp/qa-cookies/staging-full.json', 'utf8')); const HOST = 'app.staging.shopview.com', API = 'api.staging.shopview.com';
  const browser = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
  const ctx = await browser.newContext({ viewport: { width: Number(process.env.VW || 1440), height: Number(process.env.VH || 900) }, deviceScaleFactor: Number(process.env.DPR || 1), timezoneId: process.env.TZID || 'Asia/Karachi', ignoreHTTPSErrors: true, acceptDownloads: true });
  const ck = []; for (const domain of [HOST, API]) for (const [name, value] of Object.entries(c)) ck.push({ name, value, domain, path: '/', secure: true, sameSite: 'None' }); await ctx.addCookies(ck);
  await ctx.route(/\/api\/(auth\/)?(login|logout|quick-login|iam\/logout|iam\/change-location)\b/i, (r) => r.abort());
  /* the app keeps its signed-in state in localStorage ('user', 'fe_permissions_wrapper', 'location'); a borrowed cookie authenticates the API but the screen stays on
     /login until that state exists — rebuild it from the session's own profile / workplaces / permissions (recipe of aging-reports/staging/stglib.mjs), never a sign-in */
  const api = async (path) => { const r = await ctx.request.get(`https://${API}${path}`, { headers: { Accept: 'application/json', Origin: `https://${HOST}`, Referer: `https://${HOST}/` } }); let j = null; try { j = await r.json(); } catch {} return { st: r.status(), j }; };
  const pr = await api('/api/iam/view-profile/'), wp = await api('/api/staff/my-workplaces'), fp = await api('/api/auth/me/fe-permissions');
  if (pr.st !== 200 || fp.st !== 200) throw new Error('staging session not valid: profile ' + pr.st + ' perms ' + fp.st);
  const u = pr.j.data.user, wl = wp.j?.data?.collection || [], fd = fp.j.data; const dw = (process.env.STG_LOC && wl.find((x) => x.name === process.env.STG_LOC)) || wl.find((x) => x.name === 'Staging Heavy Duty - 9919') || wl.find((x) => x.is_default) || wl[0];
  const login = { role: { id: u.role_id, fePermissions: fd.fe_permissions, name: 'Admin', description: '', isDefault: true, isDeletable: false, isEditable: true },
    details: { user_id: null, intercom_data: { company: { id: process.env.STG_ORG || 'd55bc308-e61a-438d-b5f1-c7a73c89d49f' } }, name: u.first_name + ' ' + u.last_name, email: u.email, avatar_url: null, default_workplace: dw.id, workplace_timezone: dw.timezone, staff_id: null, clockable: false, created_on: null, bookkeeping_enabled: true, last_page_visited: null } };
  /* 7 Dec 2026 (2): AccountingHub list pages read user.data.details.intercom_data.company.id (useAccountingListState) — with intercom_data {} every list section
     showed "Something went wrong loading this section" (instrument fault, found by printing the error boundary's catch, s44_eb.mjs). Filled with the organization id.
     7 Dec 2026: the app shows feature-gated pages (Settings > QuickBooks, Open API, Accounting) only from localStorage "organization_features" (+ "_timestamp"),
     which a real sign-in fills; without it those menus and routes look missing (instrument fault, Rule 104). Fill it from the organization's own feature list. */
  const ORG = process.env.STG_ORG || 'd55bc308-e61a-438d-b5f1-c7a73c89d49f'; const ff = await api('/api/organization/feature-flags?organization_id=' + ORG); const FEAT = ff.j?.data?.features || [];
  await ctx.addInitScript((feat) => { try { localStorage.setItem('organization_features', JSON.stringify(feat)); localStorage.setItem('organization_features_timestamp', String(Date.now())); } catch (e) {} }, FEAT);
  await ctx.addInitScript(([lg, perms, loc, tz]) => { try { localStorage.setItem('user', JSON.stringify({ data: lg })); localStorage.setItem('fe_permissions_wrapper', JSON.stringify(perms)); localStorage.setItem('location', JSON.stringify(loc)); if (tz) localStorage.setItem('timezone', JSON.stringify(tz)); } catch (e) {} }, [login, fd, dw.id, dw.timezone]);
  const where = { name: dw.name, id: dw.id, tz: dw.timezone, workplaces: wl.map((x) => x.name) };
  const page = await ctx.newPage(); page.setDefaultTimeout(30000); let n = 0;
  const shot = async (tag) => { const f = `${OUT}/${String(++n).padStart(2, '0')}-${tag}.png`; await page.screenshot({ path: f }); return f; };
  const call = (path, body, method = 'POST') => page.evaluate(async ([u, bd, m]) => { const r = await fetch(u, { method: m, credentials: 'include', headers: { 'content-type': 'application/json', accept: 'application/json' }, body: bd ? JSON.stringify(bd) : undefined }); const t = await r.text(); let j; try { j = JSON.parse(t); } catch { j = t.slice(0, 300); } return { status: r.status, j }; }, [`https://${API}${path}`, body, method]);
  await page.goto(`https://${HOST}/workorders`, { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(6000);
  return { page, HOST, API, shot, call, where, close: () => browser.close(), signedIn: !/\/login/.test(page.url()) };
}
