// d82_po_chip.mjs — 4 Dec 2026, run 66 Design 334068: the invoice's reference chips with a Customer PO filled in (d79 left it empty, so only Work Order and Terms showed).
// Types ZZPO-068 into the Customer PO box on work order S36781-19704 (Finance tab), leaves the box, reloads and reads the chips; photographs at 1440 and 1536.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./d82/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = {};
await p.goto(`https://${s.HOST}/administration/settings`, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => { localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); localStorage.setItem('timezone', JSON.stringify('America/Edmonton')); });
await p.setViewportSize({ width: 1440, height: 900 });
const go = async () => { await p.goto(`https://${s.HOST}/workorders?search=S36781-19704`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); };
// find the work order through the search box at the top of the page (Ctrl K), as a tester would
const openByNumber = async () => { await p.goto(`https://${s.HOST}/workorders`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); await p.getByText(/^Searc/).first().click().catch(() => {}); await p.waitForTimeout(1500); await p.keyboard.type('S36781-19704'); await p.waitForTimeout(4000); o.hits = await p.locator('.q-dialog .q-item, .q-menu .q-item, [role=option]').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').slice(0, 80)).slice(0, 6)); const hit = p.locator('.q-dialog .q-item, .q-menu .q-item, [role=option]').filter({ hasText: '19704' }).first(); if (await hit.count()) await hit.click(); else await p.keyboard.press('Enter'); await p.waitForTimeout(6000); };
await openByNumber(); o.searchPic = await s.shot('search');
o.url = p.url(); const id = (p.url().match(/workorders\/([0-9a-f-]{36})/) || [])[1]; o.id = !!id;
if (id) { await p.goto(`https://${s.HOST}/workorders/${id}/finance`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000);
  const po = p.locator('input[aria-label="Customer PO"]').first(); o.poBox = await po.count(); if (o.poBox) { await po.click(); await po.fill('ZZPO-068'); await p.keyboard.press('Tab'); await p.waitForTimeout(4000); }
  await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); const t = (await p.locator('main').innerText()).replace(/\s+/g, ' ');
  o.head = (t.match(/Invoice: INV-\S+ Invoice date: \w+ \d+, \d{4} Due date: \w+ \d+, \d{4}/) || [])[0]; o.chips = (t.match(/Work Order S\S+.{0,90}?Terms ZZ Design D10 \d+/) || [])[0]; o.poValue = await po.inputValue().catch(() => null);
  await p.locator('main').getByText(/^Terms/).first().scrollIntoViewIfNeeded().catch(() => {}); await p.evaluate(() => window.scrollTo(0, 0)); o.pic = await s.shot('068-with-po');
  await p.setViewportSize({ width: 1536, height: 864 }); await p.waitForTimeout(1200); o.sideways = await p.evaluate(() => document.scrollingElement.scrollWidth > document.scrollingElement.clientWidth); o.pic1536 = await s.shot('068-with-po-1536'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await s.close(); process.exit(0);
