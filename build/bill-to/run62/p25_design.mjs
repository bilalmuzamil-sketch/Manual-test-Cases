// p25_design.mjs — 10 Dec 2026, Bill To 296732 steps 5 and 8: switch the organization's document design ON THE SCREEN — Settings > Settings > Invoice tab >
// "Legacy invoice layout" — on (picture, read back), then off again (picture, read back). Output ev/296732-design/.
import { ui } from './btui.mjs'; import { session } from './btapi.mjs'; import fs from 'fs';
const u = await ui(); const { p } = u; const a = await session(); const D = 'ev/296732-design/'; fs.rmSync(D, { recursive: true, force: true }); fs.mkdirSync(D, { recursive: true }); const o = {};
const design = async () => (await a.call('/api/organizations/invoice-settings/view')).j?.data?.documentDesign;
async function flip(want, n) { await u.s.go('/administration/settings'); await p.waitForTimeout(3500); await p.locator('main').getByText(/^\s*Invoice\s*$/).first().click(); await p.waitForTimeout(3000);
  const lab = p.locator('main').getByText(/Legacy invoice layout/).first(); await lab.evaluate((e) => e.scrollIntoView({ block: 'center' })).catch(() => {}); await p.waitForTimeout(600); const row = lab.locator('xpath=ancestor::*[.//*[contains(@class,"q-toggle")]][1]'); const tg = row.locator('.q-toggle').first();
  const state = async () => tg.getAttribute('aria-checked').catch(() => null); o[`before${n}`] = { toggle: await state(), design: await design() }; await p.screenshot({ path: `${D}${n}-before.png` });
  if ((await state()) !== String(want === 'legacy')) { await tg.click(); await p.waitForTimeout(2000); const cf = p.locator('.q-dialog:visible'); if (await cf.count()) { o[`confirm${n}`] = (await cf.last().innerText()).replace(/\s+/g, ' ').slice(0, 300); await p.screenshot({ path: `${D}${n}-confirm.png` }); await cf.last().locator('button').last().click(); await p.waitForTimeout(2500); } }
  const save = p.locator('main button:visible').filter({ hasText: /^\s*Save/ }); o[`saveBtn${n}`] = await save.count(); if (o[`saveBtn${n}`] && (await design()) !== want) { await save.first().click(); await p.waitForTimeout(2500); }
  o[`toast${n}`] = await p.locator('.q-notification:visible').allInnerTexts().catch(() => []); await p.reload(); await p.waitForTimeout(3500); await p.locator('main').getByText(/^\s*Invoice\s*$/).first().click(); await p.waitForTimeout(2500); await p.locator('main').getByText(/Legacy invoice layout/).first().evaluate((e) => e.scrollIntoView({ block: 'center' })).catch(() => {}); await p.waitForTimeout(800);
  o[`after${n}`] = { toggle: await state(), design: await design() }; await p.screenshot({ path: `${D}${n}-after.png` }); }
await flip('legacy', 1); await flip('modern', 2);
fs.writeFileSync(D + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await u.close?.(); process.exit(0);
