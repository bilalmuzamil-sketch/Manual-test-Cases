import fs from 'fs';
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); const WO='0e599dd8-7c74-43ca-9192-a70a2aa9da56', LN='2ea69e10-930c-42a2-94e0-ab533a91fa2b';
const H={Accept:'application/json','Content-Type':'application/json',Origin:'https://app.shopview.com',Referer:'https://app.shopview.com/'};
const r=await fetch('https://api.shopview.com/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})}); const ck=(r.headers.get('set-cookie')||'').match(/PHPSESSID=[^;]+/)[0]; console.log('login',r.status);
const A=async(m,p,b)=>{const x=await fetch('https://api.shopview.com'+p,{method:m,headers:{...H,Cookie:ck},body:b?JSON.stringify(b):undefined}); return [x.status,(await x.text()).slice(0,250)];};
console.log(await A('POST','/api/iam/change-location',{workplace_id:'555206ea-2a33-4ca1-a29a-5431b0f7648c',workplace_timezone:'Asia/Karachi'}));
for(const lines of [[{lineId:LN,cost:100.01}]]){ const x=await A('POST','/api/work-orders/approvals/create-approval-request',{work_order_id:WO,approval_request_lines:lines}); console.log(JSON.stringify(lines).slice(0,40),x); if(x[0]<300) break; }
