// seedwork.ts — Bill To e2e: remembers the signed-in API session (PHPSESSID + sv_sso_session) in the OS temp folder, mode 600, so the API seeding
// helpers (fixtures/api.ts) reuse the browser's sign-in. Nothing here is ever written inside the repository.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
const sessionFile = () => path.join(os.tmpdir(), 'shopview-billto-e2e', 'session.json');
export function rememberSession(host: string, api: string, cookies: { PHPSESSID: string; sv_sso_session?: string }): void {
  try { const f = sessionFile(); fs.mkdirSync(path.dirname(f), { recursive: true, mode: 0o700 }); fs.writeFileSync(f, JSON.stringify({ host, api, ...cookies, at: new Date().toISOString() }), { mode: 0o600 }); } catch { /* never breaks a sign-in */ }
}
export function currentSession(): { host: string; api: string; PHPSESSID: string; sv_sso_session?: string } | null {
  try { return JSON.parse(fs.readFileSync(sessionFile(), 'utf8')); } catch { return null; }
}
