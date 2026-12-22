import fs from 'fs';
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const H={Accept:'application/json','Content-Type':'application/json',Origin:'https://app.shopview.com',Referer:'https://app.shopview.com/'};
const r=await fetch('https://api.shopview.com/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})}); const ck=(r.headers.get('set-cookie')||'').match(/PHPSESSID=[^;]+/)[0];
await fetch('https://api.shopview.com/api/iam/change-location',{method:'POST',headers:{...H,Cookie:ck},body:JSON.stringify({workplace_id:'555206ea-2a33-4ca1-a29a-5431b0f7648c',workplace_timezone:'Asia/Karachi'})});
const x=await (await fetch('https://api.shopview.com/api/work-orders/lines/'+process.argv[2],{headers:{...H,Cookie:ck}})).json(); console.log(x.data.collection[0].work_order_display_number);
