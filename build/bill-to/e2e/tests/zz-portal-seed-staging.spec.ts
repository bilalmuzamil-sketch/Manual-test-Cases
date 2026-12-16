// zz-portal-seed-staging.spec.ts — 16 Dec 2026: two portal contacts for the section-15 portal tests on Staging (staging.portal.shopview.com got Bill To at
// 14:22 UTC). Makes customers "ZZ BT-STG Portal A/B ZZAUTOTEST" (tax Exempt) at the session's location, each with ONE contact invited to the Customer Portal
// (POST /api/contacts/create {…, email, has_portal_access: true} — what ContactDialog.vue sends, L0805). The e-mail addresses are plus-addresses of the QA lead's
// mailbox, given ONLY by env BT_SEED_PORTAL_EMAIL_A / _B (kept in /tmp, never in this file or a commit). The invitations then arrive by e-mail; accept them with
// run62/p89_accept.mjs. Writes the customer and contact ids to /tmp/claude-0/portal-stg-seed.json (chmod 600). Asserts nothing about the product.
import { test } from '../fixtures/test.js';
import { customer, setCustomer, call, EXEMPT } from '../fixtures/api.js';
import fs from 'fs';

test('seed two portal contacts on Staging @portalSeed', async ({ s }) => {
  const out: Record<string, unknown> = {};
  for (const k of ['A', 'B'] as const) {
    const email = process.env[`BT_SEED_PORTAL_EMAIL_${k}`]; if (!email) { out[k] = 'no e-mail given'; continue; }
    const name = `ZZ BT-STG Portal ${k} ZZAUTOTEST`;
    const id = await customer(s, name, null, { shop_supplies_charge: 0 }); await setCustomer(s, id, name, { shop_supplies_charge: 0 }, EXEMPT);
    const r = await call(s, '/api/contacts/create', { company_id: id, first_name: `BT-STG Portal ${k}`, last_name: 'Contact', email, has_portal_access: true });
    out[k] = { customer_id: id, name, contact_status: r.status, contact_id: r.j?.data?.contact_id ?? null };
  }
  fs.writeFileSync('/tmp/claude-0/portal-stg-seed.json', JSON.stringify(out, null, 1), { mode: 0o600 });
  console.log(JSON.stringify(out));
});
