// q.mjs — read records in the signed-in QuickBooks browser. find(num, type, customer) uses the top search box and opens the row; every record: picture + text + which stored fields hold the shipping address
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; import fs from 'fs'; const { chromium } = pkg; export const OUT = '/tmp/claude-0/qbo/out/'; fs.mkdirSync(OUT, { recursive: true });
export async function conn() { const b = await chromium.connectOverCDP('http://127.0.0.1:9333'); const c = b.contexts()[0]; const p = await c.newPage(); await p.setViewportSize({ width: 1440, height: 900 }); p.setDefaultTimeout(20000); return { b, c, p }; }
export const red = (t) => t.replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '<email>').replace(/\s+/g, ' ');
export const text = async (p) => red(await p.locator('body').innerText().catch(() => ''));
export async function search(p, num) { const top = p.getByPlaceholder(/Navigate\. Find transactions|Navigate or search/i).first(); await top.click(); await p.waitForTimeout(600); await top.fill(''); await p.keyboard.type(num, { delay: 50 }); await p.waitForTimeout(6000); }
