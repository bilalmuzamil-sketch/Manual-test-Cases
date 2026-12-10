// p66_apikey.mjs — 10 Dec 2026, Bill To API tests 296830–296837: a Public API key for the qb1 organization, made with the call Settings → Open API's
// "New credential" window makes (POST /api/open-api/credentials {name, scopes, rateLimitPerMinute}). The secret is written ONLY to /tmp/svapi/key (chmod 600), never printed.
import { session } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const scopes = ['work_orders:read', 'work_orders:write', 'invoices:read', 'customers:read', 'customers:write', 'assets:read', 'locations:read'];
const list = await a.call('/api/open-api/credentials'); const have = (list.j?.data || list.j?.data?.collection || []); console.log('existing', list.status, Array.isArray(have) ? have.map((c) => c.name) : JSON.stringify(list.j).slice(0, 150));
if (!fs.existsSync('/tmp/svapi/key')) { const r = await a.call('/api/open-api/credentials', { name: 'ZZAUTOTEST Bill To API tests', scopes, rateLimitPerMinute: 300 });
  const s = JSON.stringify(r.j); const key = (s.match(/svk_[A-Za-z0-9_]+/) || [])[0]; console.log('create', r.status, key ? 'key received' : 'NO KEY ' + s.replace(/svk_[A-Za-z0-9_]+/g, '<key>').slice(0, 300));
  if (key) { fs.writeFileSync('/tmp/svapi/key', key, { mode: 0o600 }); fs.chmodSync('/tmp/svapi/key', 0o600); } }
process.exit(0);
