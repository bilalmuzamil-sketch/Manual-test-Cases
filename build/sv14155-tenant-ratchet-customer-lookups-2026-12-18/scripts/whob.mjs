import fs from 'fs'; import {api} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const sso=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')).sv_sso_session; const B='sv_sso_session='+sso+'; '+fs.readFileSync('/tmp/orgb/cookie','utf8').trim();
for(const p of ['/api/auth/me/fe-permissions','/api/organizations/settings','/api/user','/api/users/me','/api/profile']){ const r=await api(B,'GET',p); console.log(p,r.status,JSON.stringify(r.body).replace(/"[A-Za-z0-9._%+-]+@[^"]+"/g,'"<email>"').slice(0,260)); }
