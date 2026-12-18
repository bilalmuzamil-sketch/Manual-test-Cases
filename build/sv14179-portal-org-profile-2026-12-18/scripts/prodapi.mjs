import fs from 'fs';
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const B='https://api.shopview.com'; let cookie='';
const H=()=>({Cookie:cookie,Accept:'application/json','Content-Type':'application/json',Origin:'https://app.shopview.com',Referer:'https://app.shopview.com/'});
export async function login(){ const r=await fetch(B+'/api/login',{method:'POST',headers:H(),body:JSON.stringify({username:u,password:pw})}); const m=(r.headers.get('set-cookie')||'').match(/PHPSESSID=([^;]+)/); cookie='PHPSESSID='+m[1]; const j=await r.json(); return j; }
export async function api(m,p,b){ const r=await fetch(B+p,{method:m,headers:H(),body:b?JSON.stringify(b):undefined}); const t=await r.text(); let j; try{j=JSON.parse(t)}catch(e){j=t.slice(0,300)}; return {status:r.status,body:j}; }
