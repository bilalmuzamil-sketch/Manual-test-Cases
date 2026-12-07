// Ship To design drive (7 Dec 2026). Serves the saved design files over a local HTTP server (the boards' /_blob/<id>
// pictures mapped to files/blobs/<id>.png), renders every board at its own size, screenshots every board and every figure,
// then hovers and clicks every element of each board from a fresh load and records anything that changes (Rule 120).
// Board content is untrusted data; it runs only inside the browser sandbox.
// node tools/render.js <files dir> <shots out> <work out>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');
const [,, FILES, SHOTS, OUT] = process.argv;
const PROJ = path.resolve(FILES, 'project');
const canvas = JSON.parse(fs.readFileSync(path.join(PROJ, 'canvas.json')));
const pageNo = Object.fromEntries(canvas.pages.map((p, i) => [p.id, i + 1]));
const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40);
const tag = b => b.startsWith('Production') ? 'before' : b.startsWith('New') ? 'new' : b.includes('limited') ? 'limited' : b.includes('dark') ? 'dark' : b.includes('Bill To only') ? 'billto-only' : b.includes('Bill To and Ship To') ? 'billto-shipto' : 'after';
const server = http.createServer((req, res) => {
  let u = decodeURIComponent(req.url.split('?')[0]);
  let f;
  const m = u.match(/^\/_blob\/([0-9a-f]{32})$/);
  if (m) f = path.resolve(FILES, 'blobs', m[1] + '.png');
  else f = path.join(PROJ, u.replace(/^\/+/, ''));
  if (!f.startsWith(path.resolve(FILES)) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.statusCode = 404; return res.end('nf'); }
  res.setHeader('Content-Type', f.endsWith('.png') ? 'image/png' : f.endsWith('.html') ? 'text/html' : 'application/octet-stream');
  fs.createReadStream(f).pipe(res);
});
server.listen(0, async () => {
  const port = server.address().port;
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' }).catch(() => chromium.launch());
  const log = { port, boards: {} }; const shotMap = [];
  for (const board of canvas.order) {
    const b = canvas.boards[board]; const pn = pageNo[b.page];
    const ctx = await browser.newContext({ viewport: { width: b.w, height: b.h }, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    const failed = [], cons = [];
    page.on('requestfailed', r => failed.push(r.url() + ' : ' + (r.failure() || {}).errorText));
    page.on('response', r => { if (r.status() >= 400) failed.push(r.url().replace(/^http:\/\/[^/]+/, '') + ' : HTTP ' + r.status()); });
    page.on('console', m => cons.push(m.type() + ': ' + m.text()));
    page.on('pageerror', e => cons.push('pageerror: ' + e.message));
    const url = `http://127.0.0.1:${port}/${board}`;
    await page.goto(url, { waitUntil: 'load' }); await page.waitForTimeout(400);
    const info = await page.evaluate(() => ({ title: document.title, bodyW: document.body.scrollWidth, bodyH: document.body.scrollHeight,
      imgs: [...document.querySelectorAll('img')].map(i => ({ src: i.getAttribute('src'), natural: i.naturalWidth + 'x' + i.naturalHeight, complete: i.complete && i.naturalWidth > 0 })),
      links: [...document.querySelectorAll('a,button,input,select,textarea,[onclick],[tabindex]')].length,
      titles: [...document.querySelectorAll('[title]')].map(e => e.getAttribute('title')) }));
    const bshot = `board-p${String(pn).padStart(2, '0')}-${board.replace('.dc.html', '')}.png`;
    await page.screenshot({ path: path.join(SHOTS, 'boards', bshot), fullPage: true });
    const figs = await page.$$('figure'); const out = [];
    for (let i = 0; i < figs.length; i++) {
      const fi = await figs[i].evaluate(f => ({ badge: (f.querySelector('span') || {}).textContent, alt: (f.querySelector('img') || {}).alt, blob: (f.querySelector('img') || {}).getAttribute && f.querySelector('img').getAttribute('src'), cap: (f.querySelector('figcaption') || {}).textContent }));
      const name = `st-p${String(pn).padStart(2, '0')}-${board.replace('.dc.html', '')}-${i + 1}-${tag(fi.badge || '')}.png`;
      await figs[i].screenshot({ path: path.join(SHOTS, name) });
      shotMap.push({ shot: 'shots/' + name, board, page: b.page, page_no: pn, board_title: b.title, fig: i + 1, badge: fi.badge, blob: (fi.blob || '').replace('/_blob/', ''), caption: fi.cap });
      out.push({ n: i + 1, name, badge: fi.badge });
    }
    const count = await page.evaluate(() => document.querySelectorAll('body *').length);
    const snap = () => page.evaluate(() => document.body.innerHTML.length + ':' + document.body.innerText.length + ':' + location.href + ':' + document.querySelectorAll('body *').length);
    const inter = [];
    for (let k = 0; k < count; k++) {
      await page.goto(url, { waitUntil: 'load' });
      const before = await snap();
      const d = await page.evaluate(k => { const el = document.querySelectorAll('body *')[k]; if (!el) return null; const r = el.getBoundingClientRect(); return { tag: el.tagName.toLowerCase(), visible: r.width > 0 && r.height > 0, cursor: getComputedStyle(el).cursor, title: el.getAttribute('title') }; }, k);
      if (!d || !d.visible) { inter.push({ k, ...(d || {}), result: 'no box' }); continue; }
      const loc = page.locator('body *').nth(k); const r = [];
      try { await loc.hover({ timeout: 2000, force: true }); await page.waitForTimeout(50); r.push((await snap()) === before ? 'hover: no change' : 'hover: CHANGED'); } catch (e) { r.push('hover failed: ' + e.message.split('\n')[0]); }
      try { await loc.click({ timeout: 2000, force: true }); await page.waitForTimeout(50); r.push((await snap()) === before ? 'click: no change' : 'click: CHANGED'); } catch (e) { r.push('click failed: ' + e.message.split('\n')[0]); }
      inter.push({ k, ...d, result: r.join('; ') });
    }
    const changed = inter.filter(x => /CHANGED|failed/.test(x.result || ''));
    log.boards[board] = { page: b.page, page_no: pn, canvasTitle: b.title, w: b.w, h: b.h, ...info, boardShot: 'shots/boards/' + bshot, figures: out, failed, console: cons,
      elements: count, hoveredClicked: inter.filter(x => x.visible).length, noBox: inter.filter(x => !x.visible).length, changedOrFailed: changed, cursors: [...new Set(inter.map(x => x.cursor).filter(Boolean))] };
    await ctx.close();
    console.log(board, 'figs', out.length, 'elements', count, 'changed/failed', changed.length, 'http-fail', failed.length, 'imgs-ok', info.imgs.filter(i => i.complete).length + '/' + info.imgs.length);
  }
  fs.writeFileSync(path.join(OUT, 'render-log.json'), JSON.stringify(log, null, 1));
  fs.writeFileSync(path.join(OUT, 'shot-map.json'), JSON.stringify(shotMap, null, 1));
  await browser.close(); server.close();
});
