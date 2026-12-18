import fs from 'fs';
const sso=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')).sv_sso_session; const ck=fs.readFileSync('/tmp/orgb/cookie','utf8').trim();
const fd=new FormData(); fd.append('logo',new Blob([fs.readFileSync(process.argv[2])],{type:'image/png'}),'orgb-logo.png');
const r=await fetch('https://api.staging.shopview.com/api/organization/organization-details/upload-logo',{method:'POST',headers:{Cookie:`sv_sso_session=${sso}; ${ck}`,Accept:'application/json',Origin:'https://app.staging.shopview.com',Referer:'https://app.staging.shopview.com/'},body:fd});
console.log('upload',r.status,(await r.text()).slice(0,300));
const v=await fetch('https://api.staging.shopview.com/api/iam/view-profile/',{headers:{Cookie:`sv_sso_session=${sso}; ${ck}`,Accept:'application/json'}}); const j=await v.json(); console.log('org', JSON.stringify(j.data?.organization||j.data?.user?.organization||Object.keys(j.data||{})).slice(0,300));
