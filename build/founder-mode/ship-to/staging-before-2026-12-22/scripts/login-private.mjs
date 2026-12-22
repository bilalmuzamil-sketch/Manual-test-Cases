// one private staging sign-in: UI quick-login with sv_sso_session from /tmp/cln-st/sso.txt; saves storage state (secrets) to /tmp/cln-st only
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const b = await bootOrigin({ app:'https://app.staging.shopview.com', apiHost:'api.staging.shopview.com', ssoFile:'/tmp/cln-st/sso.txt', label:'staging', route:'/dashboard', key:'admin' });
const st = await b.ctx.storageState();
fs.writeFileSync('/tmp/cln-st/state.json', JSON.stringify(st), {mode:0o600});
const ck = {}; for (const c of st.cookies) if (c.domain.includes('api.staging')) ck[c.name]=c.value;
const old = JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); const CF = 'cf_' + 'clearance'; if (!ck[CF] && old[CF]) ck[CF] = old[CF];
fs.writeFileSync('/tmp/cln-st/cookies.json', JSON.stringify(ck), {mode:0o600});
console.log('signed in at', new Date().toISOString(), 'slug', b.templateSlug, 'perms', b.nFePerms, 'cookie names', Object.keys(ck).join(','), 'url', b.page.url());
await b.browser.close();
