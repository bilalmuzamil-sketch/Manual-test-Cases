// Shared helpers for the WO/Schedule Update staging "before" seeding (no secrets; cookies read at runtime by staging-admin.mjs)
export * from '../../testing-tools/staging-admin.mjs';
// api with the app's X-Location-ID header (the SPA sends it on every call; the schedule reads the location's time zone from it)
export async function apiLoc(sessCookie, wp, method, path, body) {
  const url = 'https://api.staging.shopview.com' + path;
  const headers = { Cookie: sessCookie, Accept: 'application/json', 'X-Location-ID': wp,
    Origin: 'https://app.staging.shopview.com', Referer: 'https://app.staging.shopview.com/',
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' };
  const opts = { method, headers, redirect: 'manual' };
  if (body !== undefined) { headers['Content-Type'] = 'application/json'; opts.body = JSON.stringify(body); }
  const r = await fetch(url, opts); const t = await r.text(); let j = null; try { j = JSON.parse(t); } catch {}
  return { status: r.status, body: j ?? t };
}
