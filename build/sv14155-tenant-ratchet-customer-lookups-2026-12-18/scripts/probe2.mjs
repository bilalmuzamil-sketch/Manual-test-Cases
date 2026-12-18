import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin');
const w=await api(c,'GET','/api/staff/my-workplaces'); for (const x of w.body.data.collection) console.log('WP',x.id,x.name,x.timezone,x.country_code);
const me=await api(c,'GET','/api/auth/me'); console.log('me wp', JSON.stringify(me.body).match(/"workplace[^,]*,[^,]*/g)?.slice(0,3));
const i=await api(c,'GET','/api/bookkeeping/integration'); const d={...i.body.data}; delete d.authUrl; console.log('integ',JSON.stringify(d).slice(0,800));
const u=await api(c,'GET','/api/bookkeeping/unexported-items?page=1&rowsPerPage=100'); const col=u.body.data.collection; console.log('unexported',col.length, JSON.stringify(u.body.data).match(/"total[^,]*/)?.[0]);
const cnt={}; for (const r of col){const k=r.type+' | '+(r.errorMessage||'').slice(0,70); cnt[k]=(cnt[k]||0)+1;} console.log(cnt);
