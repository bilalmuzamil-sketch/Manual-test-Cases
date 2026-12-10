// stgapi.mjs — 9 Dec 2026, Bill To before-release captures on STAGING (QA lead: take every "before" value from ShopView and QuickBooks before Bill To
// reaches Staging). Dev quick-login with the one sv_sso_session (/tmp only), location "Staging Heavy Duty - 9919". Same calls the app makes.
import fs from 'fs';
export const API = 'api.staging.shopview.com', APP = 'https://app.staging.shopview.com', HD = 'b3c8c820-f815-4cf1-8938-10956c5ee71a';
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';
export async function session(key = 'admin', loc = HD) { const f = fs.existsSync('/tmp/qa-cookies/staging-sso.txt') ? '/tmp/qa-cookies/staging-sso.txt' : '/tmp/qa-cookies/qb1-sso.txt';
  const sso = fs.readFileSync(f, 'utf8').trim().match(/sv_sso_session=([^;\s]+)/)[1];
  const r = await fetch(`https://${API}/api/quick-login`, { method: 'POST', redirect: 'manual', headers: { Cookie: 'sv_sso_session=' + sso, 'User-Agent': UA, Accept: 'application/json', 'Content-Type': 'application/json', Origin: APP }, body: JSON.stringify({ key }) });
  const ph = (r.headers.get('set-cookie') || '').match(/PHPSESSID=([^;]+)/)?.[1]; if (!ph) throw new Error('quick-login failed ' + r.status); const cookie = `sv_sso_session=${sso}; PHPSESSID=${ph}`;
  const call = async (path, body, method) => { const m = method || (body === undefined ? 'GET' : 'POST'); const x = await fetch(`https://${API}${path}`, { method: m, headers: { Cookie: cookie, 'User-Agent': UA, Accept: 'application/json', Origin: APP, 'x-location-id': loc, ...(body !== undefined ? { 'Content-Type': 'application/json' } : {}) }, body: body !== undefined ? JSON.stringify(body) : undefined }); const t = await x.text(); let j = null; try { j = JSON.parse(t); } catch { j = t.slice(0, 300); } return { status: x.status, j }; };
  return { call, sso, ph, cookie };
}
