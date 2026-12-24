// 65-street-after-refusal.spec.ts — same as 62 for the same STREET: another person saved the same address first, the save is refused with "Already saved as …"; the user corrects the street and saves again. WIN=customer|asset; HOW=refused|fresh (fresh = control: the street is corrected BEFORE any refusal, nobody else saved)
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import * as H from '../st.js'; import * as A from '../../../bill-to/e2e/fixtures/api.js'; import { APP } from '../../../bill-to/e2e/fixtures/boot.js';
const D = '/tmp/claude-0/shipto/same';
test('street after refusal', async ({ s }) => {
  test.setTimeout(220000);
  const W = process.env.WIN || 'customer', how = process.env.HOW || 'refused', tag = `${W}-${how}${process.env.N || ''}`; const T = Date.now() % 1e5;
  const co = await H.customer(s, `ST-TS-${T} Shop`, null, { ...H.CA }); const p = s.page; const log = (...a: any[]) => console.log('>>', tag, ...a); const mine = `ST-TS-${T} Mine`, theirs = `ST-TS-${T} Theirs`;
  if (W === 'asset') { const a = await A.asset(s, co, `ST-TS-${T} Unit`); await p.goto(`${APP}/customers/vehicle/${a.vehicle_id}/work-orders?companyId=${co}`, { waitUntil: 'domcontentloaded' }); await p.locator('[data-test-id=button_edit_vehicle]').click({ timeout: 40000 }); await p.waitForTimeout(2500); }
  else { await p.goto(`${APP}/customers/${co}/work-orders`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(3000); await H.openEdit(p); }
  await H.clickAdd(p); await H.type(p, 'name', mine); await H.type(p, 'a1', '2309 Main Street'); await H.type(p, 'city', 'Vernon'); await H.type(p, 'pc', 'V1T 3E9'); await H.choose(p, 'state_or_province', 'British Columbia'); await H.saveAddr(p); log('windows after adding', await H.wins(p));
  const save = async (k: string) => {
    let ans = '';
    const w = p.waitForResponse((r) => r.request().method() === 'POST' && /\/api\/(customers|vehicles)\/change/.test(r.url()), { timeout: 60000 }).then(async (r) => {
      let b: any = {}; try { b = JSON.parse(r.request().postData() || '{}'); } catch {}
      log('SENT', JSON.stringify(Object.fromEntries(Object.entries(b).filter(([q]) => /ship/i.test(q)))).replace(/"(phone|tax_id|address_2|country_code|state_or_province|city)":[^,}]*,?/g, '').slice(0, 700));
      ans = `${r.status()} ${r.status() >= 400 ? (await r.text()).slice(0, 160) : ''}`; }).catch(() => { ans = 'no answer in 60 s'; });
    await H.dlg(p).locator('button').filter({ hasText: /^\s*Save\s*$/ }).last().click(); await w; await p.waitForTimeout(900);
    const t = (await p.locator('.q-notification').allInnerTexts()).map(H.norm); await p.screenshot({ path: `${D}/street-${tag}-${k}.png` }); await p.waitForTimeout(1500);
    log(k, 'ANSWER', ans, '| messages', JSON.stringify(t), '| windows open', await H.wins(p)); };
  if (how === 'refused') { await H.addAddr(s, co, { name: theirs, a1: '2309 Main Street', city: 'Vernon', pc: 'V1T 3E9' }); await save('first'); await p.waitForTimeout(6000); }
  await H.clickRowEdit(p, mine); await H.type(p, 'a1', '4409 Water Street'); await p.screenshot({ path: `${D}/street-${tag}-edit.png` }); await H.saveAddr(p); log('after correcting: windows', await H.wins(p));
  await H.openList(p); await p.waitForTimeout(600); await p.screenshot({ path: `${D}/street-${tag}-list.png` }); await p.keyboard.press('Escape'); await p.waitForTimeout(500);
  await save('second'); log('SAVED', JSON.stringify((await H.addrs(s, co)).map((x: any) => [x.name, x.address_1])));
});
