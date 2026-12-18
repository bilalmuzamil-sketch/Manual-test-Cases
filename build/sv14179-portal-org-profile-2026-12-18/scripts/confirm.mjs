import fs from 'fs';
const pw=fs.readFileSync('/tmp/orgb/pw','utf8').trim();
const q='email=bilal.muzamil%2Bsv14179%40shopview.com&expires=1799324910&id=957c427e-b46e-4424-9db2-0ae3ded93112&signature=a9V3QSx-HZStnYWL_ILs4-BXOK8tqCaoZNzkVQZKGPw&token=68xeK%2BFGPk9VXsJxW%2BMyv25sITYWpPYZttBMXKjsKhM%3D';
const sso=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')).sv_sso_session; const H={Cookie:'sv_sso_session='+sso,'Content-Type':'application/json',Accept:'application/json',Origin:'https://app.staging.shopview.com',Referer:'https://app.staging.shopview.com/'};
let r=await fetch('https://api.staging.shopview.com/api/confirm-invitation?'+q,{method:'POST',headers:H,body:JSON.stringify({password:pw,repeat_password:pw})});
console.log('confirm',r.status,(await r.text()).slice(0,200));
r=await fetch('https://api.staging.shopview.com/api/login',{method:'POST',headers:{...H},body:JSON.stringify({username:'bilal.muzamil+sv14179@shopview.com',password:pw})});
const sc=r.headers.get('set-cookie')||''; console.log('login',r.status,(await r.text()).slice(0,200),'cookie?',/PHPSESSID/.test(sc));
fs.writeFileSync('/tmp/orgb/cookie',(sc.match(/PHPSESSID=[^;]+/)||[''])[0]);
