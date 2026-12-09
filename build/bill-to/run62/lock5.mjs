// lock5.mjs — 9 Dec 2026, Bill To run 62 section 05: readers for the locked Bill To field, shared by s05 (admin) and s05r (restricted roles).
export const norm = (t) => (t || '').replace(/\s+/g, ' ').trim();
export const BT = (q) => q.locator('label').filter({ hasText: /^\s*Bill To/ }).first();
export const toastLoc = (q) => q.locator('.q-notification:visible').last();
export async function fieldState(q) { const f = BT(q); const txt = norm(await f.innerText().catch(() => '')); const inp = f.locator('input').first();
  return { text: txt, arrow: txt.includes('arrow_drop_down'), readonlyAttr: await inp.getAttribute('readonly').catch(() => null), cls: (await f.getAttribute('class').catch(() => '')).split(' ').filter((c) => /readonly|disable/.test(c)) }; }
export async function tip(q) { await q.mouse.move(5, 300); await q.waitForTimeout(600); const bb = await BT(q).boundingBox({ timeout: 8000 }).catch(() => null); if (!bb) return "(field not found)"; await q.mouse.move(bb.x + 30, bb.y + 30); await q.waitForTimeout(5000); return norm((await q.locator('.q-tooltip:visible, [role=tooltip]:visible').allInnerTexts().catch(() => [])).join(' | ')) || '(no tooltip)'; }
export async function toast(q) { const ts = q.locator('.q-notification:visible'); const n = await ts.count(); if (!n) return { n: 0 }; const t = ts.last(); return { n, text: norm(await t.innerText()), buttons: (await t.locator('button').allInnerTexts()).map(norm).filter(Boolean) }; }
export async function clickBT(q, { tap = false } = {}) { await q.mouse.move(5, 300); await q.waitForTimeout(500); if (tap) { const bb = await BT(q).boundingBox(); await q.touchscreen.tap(bb.x + 40, bb.y + bb.height / 2); } else await BT(q).click(); await q.waitForTimeout(1500);
  return { toast: await toast(q), menu: await q.locator('.q-menu:visible .q-item').count(), at: Date.now() }; }
export async function goneAfter(q, since, ms) { const w = since + ms - Date.now(); if (w > 0) await q.waitForTimeout(w); return await q.locator('.q-notification:visible').count(); }
