// crfin.mjs — 10 Dec 2026: where does a Finance tab show a credit issued from its invoice? Opens the Finance tab of the given seedcr key, records the
// whole page text (left Financial Info panel + main), every element whose text mentions "Credit"/"CM12289", and a FULL-PAGE picture. Read-only.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedcr.json')); const k = process.argv[2] || 'S10-3'; const o = S[k]; const u = await ui(); const { p, norm } = u;
await u.openJob(k === 'S10-3' ? `/parts/part-sale/${o.id}/part-requests` : `/workorders/${o.id}`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(6000);
const r = { left: norm(await p.locator('aside, .q-drawer, [class*=left]').first().innerText().catch(() => '')).slice(0, 800), credits: await p.locator('body *').evaluateAll((es) => es.filter((e) => e.children.length === 0 && /credit|CM12289/i.test(e.textContent || '')).map((e) => e.textContent.replace(/\s+/g, ' ').trim()).slice(0, 30)) };
r.body = norm(await p.locator('body').innerText()).slice(0, 3000); await p.screenshot({ path: `ev/zz-crfin-${k}.png`, fullPage: true }); console.log(JSON.stringify(r, null, 1)); await u.close?.(); process.exit(0);
