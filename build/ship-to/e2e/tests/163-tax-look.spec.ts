// 163-tax-look.spec.ts — 28 Dec 2026 (SV-15078): READ ONLY look at the test site: taxes with their flags, locations, features, vendor/customer/work order list shapes, and whether the public API answers.
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import * as H from '../st.js';
test('look', async ({ s }) => { test.setTimeout(300000); const J = (x: any, n = 600) => JSON.stringify(x)?.slice(0, n);
  const l = (await H.call(s, '/api/taxes?pagination%5BrowsPerPage%5D=5000')).j?.data; const T: any[] = Array.isArray(l) ? l : l?.collection ?? []; console.log('TAXES', T.length, 'KEYS', Object.keys(T[0]).join()); console.log(T.slice(0, 40).map((t) => `${t.name}|def ${t.isDefault}|del ${t.isDeletable}`).join('\n')); console.log('ONE', J(T[0], 900));
  const w = (await H.call(s, '/api/workplaces?per_page=100')).j?.data; const W: any[] = Array.isArray(w) ? w : w?.collection ?? []; console.log('LOC', W.map((x) => `${x.name} tax ${J(x.tax, 90)} ${x.tax_id}`).join('\n'), Object.keys(W[0]).join()); console.log('HOME', process.env.BT_WORKPLACE_ID);
  console.log('ORGS', J((await H.call(s, '/api/organizations')).j)); const me = (await H.call(s, '/api/auth/me')).j?.data; console.log('ME', J(me?.organization ?? me, 300)?.replace(/[\w.+-]+@[\w.-]+/g, '<mail>'));
  const org = W[0].organization_id ?? W[0].organizationId; console.log('FLAGS', J((await H.call(s, '/api/organization/feature-flags?organization_id=' + org)).j, 1500));
  const v = (await H.call(s, '/api/parts-catalogue/vendors?pagination%5BrowsPerPage%5D=3')).j?.data; console.log('VEND', v?.pagination ? J(v.pagination) : Object.keys(v || {}), J((v?.collection ?? v)?.[0], 1200));
  const c = (await H.call(s, '/api/customers?limit=2')).j?.data; console.log('CUST', Object.keys(c || {}), J((c?.collection ?? c)?.[0], 1500), J(c?.pagination));
  const o = (await H.call(s, '/api/work-orders?pagination%5BrowsPerPage%5D=2&pagination%5Bpage%5D=1')).j?.data; console.log('WO', Object.keys(o || {}), J((o?.work_orders ?? o?.collection ?? o)?.[0], 1500), J(o?.pagination));
  console.log('CRED', J((await H.call(s, '/api/open-api/credentials')), 500)); console.log('USERS', J(((await H.call(s, '/api/quick-login/users')).j?.data?.collection || []).map((u: any) => ({ ...u, email: undefined })), 700));
  console.log('INTERNAL', J((await H.call(s, '/api/internal-work-orders/categories')).j, 900)); });
