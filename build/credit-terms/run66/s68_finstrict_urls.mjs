// s68_finstrict_urls.mjs — 9 Dec 2026, C723990 follow-up: as ZZAUTOTEST CT FinOnly with role "ZZ CT FinOnly" reduced to ONLY Settings + Finance (s67: fe-permissions =
// settingsFinance, viewHistoryLogs), open Credit Terms and Payment Methods by address and read the avatar menu — Payment Methods is the S1-N1 comparison ("same
// behavior as Payment Methods"). switch-user / exit-switch-user on the Staging dev Admin session (renewed with quick-login afterwards).
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s68/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = { at: new Date().toISOString() }; let switched = false;
try { o.build = await p.evaluate(() => document.querySelector('meta[name=app-version]')?.content || null);
  // admin positive control: the Settings left menu's Finance links
  await p.goto(`https://${s.HOST}/administration/credit-terms`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000);
  o.adminFinanceLinks = await p.evaluate(() => [...document.querySelectorAll('a')].filter((a) => /Payment Methods|Credit Terms/.test(a.innerText)).map((a) => [a.innerText.trim(), a.getAttribute('href')]));
  const sw = await s.call('/api/switch-user', { user_id: 'b2854c38-f499-4eee-80e1-f3a10039b072' }); o.switch = sw.status; if (sw.status >= 300) throw new Error('switch ' + sw.status); switched = true;
  const fe = (await s.call('/api/auth/me/fe-permissions', null, 'GET')).j?.data ?? null; o.perms = (fe?.fe_permissions || []).map((x) => x.code || x.name);
  o.apiCreditTerms = (await s.call('/api/organizations/finance/credit-terms', null, 'GET')).status;
  const ctx = await p.context().browser().newContext({ storageState: await p.context().storageState(), viewport: { width: 1440, height: 900 }, timezoneId: 'Asia/Karachi', ignoreHTTPSErrors: true });
  await ctx.route(/\/api\/(auth\/)?(login|logout|quick-login|iam\/logout)\b/i, (rt) => rt.abort());
  await ctx.addInitScript(([u, f, loc]) => { try { localStorage.setItem('user', JSON.stringify({ data: u })); if (f) localStorage.setItem('fe_permissions_wrapper', JSON.stringify(f)); localStorage.setItem('location', JSON.stringify(loc)); } catch {} }, [sw.j?.data ?? null, fe, s.where.id]);
  const q = await ctx.newPage(); let n = 0; const shot = async (t) => { const f = `${OUT}/${String(++n).padStart(2, '0')}-${t}.png`; await q.screenshot({ path: f }); return f; };
  await q.goto(`https://${s.HOST}/workorders`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(5000); o.home = q.url();
  const av = q.locator('header').getByText(/^[A-Z]{2}$/).last(); await av.click().catch(() => {}); await q.waitForTimeout(1500); o.avatarMenu = (await q.locator('.q-menu:visible').last().innerText().catch(() => '')).replace(/\s+/g, ' '); o.picMenu = await shot('avatar-menu'); await q.keyboard.press('Escape');
  for (const [k, path] of [['creditTerms', '/administration/credit-terms'], ['paymentMethods', (o.adminFinanceLinks.find((x) => /Payment/.test(x[0])) || [])[1] || '/administration/payment-methods']]) {
    await q.goto(`https://${s.HOST}${path}`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(5000); o[k] = { path, url: q.url(), text: (await q.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 200), left: (await q.locator('aside, .q-drawer').first().innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300) }; o[k].pic = await shot(k); }
  await ctx.close();
} catch (e) { o.ERR = String(e).slice(0, 300); }
finally { if (switched) { o.exit = (await s.call('/api/exit-switch-user', {})).status; } fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); }
console.log(JSON.stringify(o).slice(0, 4000)); await s.close(); process.exit(0);
