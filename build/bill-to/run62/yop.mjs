// yop.mjs — 10 Dec 2026: read a PUBLIC yopmail inbox (no real person) in a page of the given browser context (L0454 recipe: frames ifinbox / ifmail).
// inbox(ctx, box) → { list: [first 8 rows], mail: { text, files } of the newest mail, shot } ; open(ctx, box, i) opens row i. The page is closed after.
export async function inbox(ctx, box, { shot, open = 0 } = {}) { const pg = await ctx.newPage(); const o = { box };
  try { await pg.goto(`https://yopmail.com/en/?login=${box}`, { waitUntil: 'domcontentloaded', timeout: 45000 }); await pg.waitForTimeout(5000);
    const fr = pg.frame({ name: 'ifinbox' }); o.list = fr ? await fr.evaluate(`[...document.querySelectorAll('.m, .lm')].map(e => e.innerText.replace(/\\s+/g, ' ').trim()).slice(0, 8)`).catch(() => []) : 'no inbox frame';
    if (fr && Array.isArray(o.list) && o.list.length) { await fr.locator('.m, .lm').nth(open).click().catch(() => {}); await pg.waitForTimeout(3500);
      const fm = pg.frame({ name: 'ifmail' }); if (fm) o.mail = await fm.evaluate(`(() => ({ text: document.body.innerText.replace(/\\s+/g, ' ').slice(0, 900), files: [...document.querySelectorAll('a')].map(a => a.innerText.trim()).filter(t => /\\.(jpe?g|png|pdf|gif)$/i.test(t)) }))()`).catch((e) => ({ err: String(e).slice(0, 100) })); }
    if (shot) await pg.screenshot({ path: shot }).catch(() => {});
  } catch (e) { o.err = String(e).slice(0, 160); } await pg.close().catch(() => {}); return o; }
