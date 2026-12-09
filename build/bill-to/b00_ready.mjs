// b00_ready.mjs — 9 Dec 2026, Bill To (TMS run 62) readiness check on QA site qb1.qa.shopview.com with the QA lead's cookies (/tmp/qa-cookies/qb1-full.json):
// signed in?, who, permissions, build marker, locations, and which locations are connected to QuickBooks (QA lead: "QB is connected to Fort Worth Fleet Location").
import { qaStart } from '../credit-terms/run66/qalib.mjs'; import fs from 'fs';
process.env.QAFILE = process.env.QAFILE || '/tmp/qa-cookies/qb1-full.json';
const OUT = new URL('./b00/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = { at: new Date().toISOString(), url: p.url(), hosts: s.hosts };
const api = (path) => p.evaluate(async ([u]) => { const r = await fetch(u, { credentials: 'include', headers: { accept: 'application/json' } }); let j = null; try { j = await r.json(); } catch {} return { st: r.status, j }; }, [path]);
try { o.build = await p.evaluate(() => document.querySelector('meta[name=app-version]')?.content || null);
  const A = 'https://' + (s.hosts.find((h) => /api/.test(h)) || s.HOST.replace(/^([^.]+)\./, '$1api.'));
  o.apiHost = A; const me = await api(A + '/api/iam/view-profile/'); o.me = [me.st, me.j?.data?.user?.email, me.j?.data?.user?.first_name];
  const fe = await api(A + '/api/auth/me/fe-permissions'); o.perms = [fe.st, (fe.j?.data?.fe_permissions || []).length, fe.j?.data?.template_slug];
  const wp = await api(A + '/api/staff/my-workplaces'); o.workplaces = (wp.j?.data?.collection || []).map((w) => [w.name, w.id, w.timezone]);
  o.pic = await s.shot('home');
} catch (e) { o.ERR = String(e).slice(0, 300); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await s.close(); process.exit(0);
