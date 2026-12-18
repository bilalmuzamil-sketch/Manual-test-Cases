import fs from 'fs';
import {login,api} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin');
const mode=process.argv[2];
const g=await api(c,'GET','/api/organizations/settings'); const S=g.body.data;
const F='/home/user/Manual-test-Cases/build/sv14053-lines-refresh-2026-12-18/org-settings-before.json';
if(mode==='read'){ console.log(JSON.stringify(S).slice(0,600)); }
if(mode==='on'){ if(!fs.existsSync(F)) fs.writeFileSync(F,JSON.stringify(S,null,1)); const body={...S,requireReview:true}; const r=await api(c,'POST','/api/organizations/settings/change',body); console.log('change',r.status,JSON.stringify(r.body).slice(0,300)); const g2=await api(c,'GET','/api/organizations/settings'); console.log('now requireReview=',g2.body.data.requireReview); }
if(mode==='restore'){ const B=JSON.parse(fs.readFileSync(F)); const r=await api(c,'POST','/api/organizations/settings/change',B); console.log('restore',r.status); const g2=(await api(c,'GET','/api/organizations/settings')).body.data; const diff=Object.keys(B).filter(k=>JSON.stringify(B[k])!==JSON.stringify(g2[k])); console.log('fields differing from before:',JSON.stringify(diff)); }
