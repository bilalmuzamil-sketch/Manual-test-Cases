// QuickBooks sandbox probe helper — READ-ONLY walks. Cookies come from /tmp/qbo/cookies.json (never committed).
import fs from 'fs'; import { createRequire } from 'module';
const require = createRequire('/home/user/Manual-test-Cases/'); const { chromium } = require('playwright');
export async function qbo(dir) {
  fs.mkdirSync(dir, { recursive: true });
  const PORT = fs.readFileSync('/tmp/atlassian/bridge-port.txt', 'utf8').trim();
  const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN || '/usr/bin/google-chrome', headless: true,
    proxy: { server: `http://127.0.0.1:${PORT}` }, args: ['--no-sandbox', '--ignore-certificate-errors', '--disable-blink-features=AutomationControlled'] });
  const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 }, ignoreHTTPSErrors: true,
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  await ctx.addCookies(JSON.parse(fs.readFileSync('/tmp/qbo/cookies.json', 'utf8')));
  const page = await ctx.newPage(); let n = 0;
  const shot = async (name) => { n++; const f = `${dir}/${String(n).padStart(2,'0')}-${name}.png`; await page.screenshot({ path: f }); const t = (await page.locator('body').innerText().catch(()=>'')).replace(/\s+/g,' '); fs.writeFileSync(f.replace('.png','.txt'), t); console.log(f.split('/').pop(), page.url(), t.length); return t; };
  return { browser, ctx, page, shot };
}
