// mkroles5.mjs — 9 Dec 2026, Bill To run 62 section 05: the restricted roles the toast-button tests need (Admin template, listed switches/ticks OFF,
// read back) and one staff member each at Fort Worth. Output roles5.json (names, read-back, staff ids — no secrets).
import { roleSession } from './btrole.mjs'; import fs from 'fs';
const R = await roleSession(); const out = {};
const ONLY5 = process.env.ONLY; for (const [name, off, email, last] of [['ZZ BT NoCustCE', ['custCE'], 'zz.bt.nocustce@qa.shopview.local', 'NoCustCE'], ['ZZ BT NoSFD', ['sfd'], 'zz.bt.nosfd@qa.shopview.local', 'NoSFD'], ['ZZ BT NoInvView', ['invView'], 'zz.bt.noinvview@qa.shopview.local', 'NoInvView'], ['ZZ BT NoCustView', ['custView'], 'zz.bt.nocustview@qa.shopview.local', 'NoCustView'], ['ZZ BT NoInvSFD', ['invView', 'sfd'], 'zz.bt.noinvsfd@qa.shopview.local', 'NoInvSFD'], ['ZZ BT NoAPARCust', ['apar', 'custView'], 'zz.bt.noaparcust@qa.shopview.local', 'NoAPARCust']]) {
  if (ONLY5 && !ONLY5.split(',').includes(name)) continue; try { const rid = await R.roleId(name); const role = rid ? { existed: rid } : await R.ensureRole(name, off); const st = await R.ensureStaff(email, last, name); out[name] = { role: JSON.stringify(role).slice(0, 400), staff: st.row && { id: st.row.id, staff_id: st.row.staff_id, role_id: st.row.role_id }, rid: st.rid }; }
  catch (e) { out[name] = { err: String(e).slice(0, 300) }; } fs.writeFileSync('roles5.json', JSON.stringify(out, null, 1)); console.log(name, JSON.stringify(out[name]).slice(0, 300)); }
await R.close(); process.exit(0);
