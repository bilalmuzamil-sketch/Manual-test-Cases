// b22_qb_switch_probe.mjs — 11 Dec 2026: with a saved Intuit session that lands in another sandbox company, find a URL that switches to CID
// (default STAGING Canada 9341456794918254). Read-only; no password typed; pictures in the scratchpad only. Prints which route worked.
import { qbStart } from '../credit-terms/run66/qblib.mjs';
const CID = process.env.CID || '9341456794918254'; const H = 'https://sandbox.qbo.intuit.com'; process.env.ALLOWSIGNIN = '1';
const q = await qbStart('/tmp/claude-0/-home-user-Manual-test-Cases/126e0959-4bca-54ed-8b95-71a191ca38d1/scratchpad/b22/', process.env.WHICH || 'billto-stg'); const p = q.page;
const cur = async () => (await p.context().cookies()).find((c) => c.name === 'qbo.currentcompanyid')?.value;
const routes = [`${H}/app/switchCompany?companyId=${CID}`, `${H}/qbo/switchCompany?companyId=${CID}`, `${H}/app/homepage?companyId=${CID}`, `${H}/login?deeplinkcompanyid=1&switch=1`, `${H}/app/multiCompanySwitch`];
await p.goto(`${H}/app/homepage`, { waitUntil: 'domcontentloaded', timeout: 90000 }).catch(() => {}); await p.waitForTimeout(12000); console.log('start', await cur(), p.url().replace(/\?.*/, ''));
for (const r of routes) { await p.goto(r, { waitUntil: 'domcontentloaded', timeout: 90000 }).catch((e) => console.log('nav err', String(e).slice(0, 80))); await p.waitForTimeout(15000);
  const t = (await q.text()).slice(0, 200).replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '<email>').replace(/Welcome, [^!]*!/g, ''); const c = await cur(); console.log(r.replace(H, ''), '→', c, p.url().replace(/\?.*/, ''), '|', t.slice(0, 120));
  if (/STAGING Canada/.test(t) && !/Choose|select your company/i.test(t)) { /* chooser text */ }
  if (/select your company|Choose your company|Use a different account/i.test(t)) { const el = p.getByText('STAGING Canada', { exact: true }).first(); if (await el.count()) { await el.click(); await p.waitForTimeout(20000); console.log('picked →', await cur(), p.url().replace(/\?.*/, '')); } }
  if ((await cur()) === CID) { console.log('SWITCHED via', r); break; } }
await q.close(); process.exit(0);
