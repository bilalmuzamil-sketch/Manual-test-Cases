import fs from 'fs';
const [ENV,MODE]=process.argv.slice(2);
let api;
if(ENV==='staging'){ const m=await import('/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'); const {sessCookie:c}=await m.login('admin'); api=async(mt,p,b)=>{const r=await m.api(c,mt,p,b); return {status:r.status,body:r.body};}; }
else { const m=await import('/tmp/claude-0/s/603979787929/scratchpad/prodapi.mjs'); await m.login(); api=m.api; }
const F=`/home/user/Manual-test-Cases/build/sv13947-po-deadlock-2026-12-18/org-settings-before-${ENV}.json`;
const S=(await api('GET','/api/organizations/settings')).body.data;
if(MODE==='off'){ if(!fs.existsSync(F)) fs.writeFileSync(F,JSON.stringify(S,null,1)); const r=await api('POST','/api/organizations/settings/change',{...S,requireOrderingParts:false}); const n=(await api('GET','/api/organizations/settings')).body.data; console.log(ENV,'change',r.status,'requireOrderingParts now',n.requireOrderingParts); }
if(MODE==='restore'){ const B=JSON.parse(fs.readFileSync(F)); const r=await api('POST','/api/organizations/settings/change',B); const n=(await api('GET','/api/organizations/settings')).body.data; const diff=Object.keys(B).filter(k=>JSON.stringify(B[k])!==JSON.stringify(n[k])); console.log(ENV,'restore',r.status,'fields differing:',JSON.stringify(diff)); }
