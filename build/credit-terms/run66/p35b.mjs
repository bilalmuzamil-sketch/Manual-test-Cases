// p35b.mjs — 4 Dec 2026: list the quick-login buttons (QLLIST=1) and sign in as the user named in QL; print who the app says is signed in.
import { qaStart } from './qalib.mjs';
const s = await qaStart(new URL('./p35/', import.meta.url).pathname); const u = await s.page.evaluate(() => { try { const j = JSON.parse(localStorage.getItem('user')); const d = j.data || j; return { name: [d.first_name, d.last_name].join(' '), email: d.email, role: d.role?.name, id: d.id }; } catch (e) { return String(e); } });
console.log('SIGNED IN', JSON.stringify(u), s.page.url()); await s.close(); process.exit(0);
