// p75_longtip.mjs — 10 Dec 2026, Bill To run 62 370914 re-probe: on invoiced work order BT-D-84 (long payer), hover EXACTLY on the name text
// (.bill-to-name) and on the caption, wait 6 s each, record every tooltip; positive control = the same hover on the editable long name of BT-S3-23 (309179).
import { ui } from './btui.mjs'; import { norm } from './lock5.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedC.json')); const S3 = JSON.parse(fs.readFileSync('seed03.json')); const u = await ui(); const { p } = u; u.test(370914, true); const out = {};
const tips = async () => norm((await p.locator('.q-tooltip:visible, [role=tooltip]:visible').allInnerTexts().catch(() => [])).join(' | ')) || '(none)';
async function probe(tag, path) { await u.openJob(path); const nm = p.locator('.bill-to-name').first(); const r = {}; r.nameCount = await nm.count(); const b = await nm.boundingBox().catch(() => null); r.nameBox = b && [b.x, b.y, b.width, b.height].map(Math.round);
  await p.mouse.move(700, 450); await p.waitForTimeout(800); if (b) { await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await p.waitForTimeout(6000); r.onName = await tips(); await p.screenshot({ path: `ev/370914/Screenshot-4-${tag}-name-hover.png` }); }
  await p.mouse.move(700, 450); await p.waitForTimeout(800); const cap = p.locator('text=Bill To').first(); const c = await cap.boundingBox().catch(() => null); if (c) { await p.mouse.move(c.x + 10, c.y + c.height / 2); await p.waitForTimeout(6000); r.onCaption = await tips(); }
  out[tag] = r; fs.writeFileSync('ev/370914/probe-longtip.json', JSON.stringify(out, null, 1)); console.log(tag, JSON.stringify(r)); }
await probe('locked', `/workorders/${S['D-84'].id}`); const k = Object.keys(S3).find((x) => /S3-23/.test(x) && S3[x].id); if (k) await probe('control', `/workorders/${S3[k].id}`);
await u.close?.(); process.exit(0);
