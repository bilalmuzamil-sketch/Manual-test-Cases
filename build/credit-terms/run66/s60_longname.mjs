// s60_longname.mjs — 7 Dec 2026, run 66 333894 / case C724015 re-check against S5-R14 as Chris changed it (PRD v15, story SV-11674 10:01 EST): card and OPEN list never
// cut off (wrap); the CLOSED Credit Terms field shows one line and ends a long name with "...". Staging Heavy Duty. Term A (31 chars, made default), term B (31 chars)
// held by customer A then deactivated. The shop's default is put back afterwards and read back.
import { stgStart } from './stglib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
const OUT = new URL('./s60/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const m = MV(s); const o = {}; const n = String(Date.now() % 1e4).padStart(4, '0');
const NA = ('ZZ CT894 Long Default Name ' + n).slice(0, 31).padEnd(31, 'X'), NB = ('ZZ CT894 Long Inactive Nam ' + n).slice(0, 31).padEnd(31, 'Y');
const list = async () => (await s.call('/api/organizations/finance/credit-terms', null, 'GET')).j?.data?.credit_terms || [];
let prevDefault;
try { const L0 = await list(); prevDefault = L0.find((t) => t.is_default); o.prevDefault = prevDefault?.name; o.names = [NA, NB, NA.length, NB.length];
  const ca = await s.call('/api/organizations/finance/credit-terms', { name: NA, kind: 'net_days', days: 21 }); const cb = await s.call('/api/organizations/finance/credit-terms', { name: NB, kind: 'net_days', days: 22 }); o.create = [ca.status, cb.status, ca.status >= 300 ? JSON.stringify(ca.j).slice(0, 200) : ''];
  let L = await list(); const A = L.find((t) => t.name === NA), B = L.find((t) => t.name === NB);
  o.mkDefault = (await s.call(`/api/organizations/finance/credit-terms/${A.id}/make-default`, { version: A.version })).status;
  const c = await m.createCustomer('ZZ CT894 Customer ' + n, NB, 0); o.customer = c.id;
  L = await list(); const B2 = L.find((t) => t.id === B.id); o.deactivate = (await s.call(`/api/organizations/finance/credit-terms/${B.id}/deactivate`, { version: B2.version })).status;
  await p.goto(`https://${s.HOST}/customers/${c.id}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000);
  o.s1 = await p.evaluate((nb) => { const el = [...document.querySelectorAll('main *')].find((e) => e.children.length === 0 && e.textContent.includes(nb)); if (!el) return null; return { text: el.textContent.trim(), cut: el.scrollWidth > el.clientWidth + 1, ellipsis: getComputedStyle(el).textOverflow }; }, NB); o.pic1 = await s.shot('894-card');
  await p.locator('main').getByText('edit_note', { exact: true }).first().click(); await p.waitForTimeout(4000); const D = p.locator('.q-dialog:visible').last();
  const f = D.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /^\s*Credit Terms/ }) }).first();
  o.s2 = await f.evaluate((el) => { const nat = el.querySelector('.q-field__native, .q-field__input'); const span = nat && (nat.querySelector('span') || nat); return { text: (span?.textContent || '').trim(), oneLine: span ? span.getBoundingClientRect().height < 30 : null, overflow: span ? span.scrollWidth > span.clientWidth + 1 : null, textOverflow: span ? getComputedStyle(span).textOverflow : null, whiteSpace: span ? getComputedStyle(span).whiteSpace : null }; }); o.pic2 = await s.shot('894-edit-closed');
  await f.click(); await p.waitForTimeout(2000); o.s3 = await p.evaluate((names) => [...document.querySelectorAll('.q-menu .q-item')].map((i) => ({ t: i.innerText.replace(/\s+/g, ' ').trim(), cut: [...i.querySelectorAll('*')].some((e) => e.children.length === 0 && e.scrollWidth > e.clientWidth + 1) })).filter((x) => names.some((nm) => x.t.includes(nm))), [NA, NB]); o.pic3 = await s.shot('894-open-list');
  await p.keyboard.press('Escape');
} catch (e) { o.ERR = String(e).slice(0, 400); o.errPic = await s.shot('error').catch(() => ''); }
try { if (prevDefault) { const L = await list(); const pd = L.find((t) => t.id === prevDefault.id); o.restore = (await s.call(`/api/organizations/finance/credit-terms/${pd.id}/make-default`, { version: pd.version })).status; o.defaultNow = (await list()).find((t) => t.is_default)?.name; } } catch (e) { o.restoreErr = String(e).slice(0, 200); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3500)); await s.close(); process.exit(0);
