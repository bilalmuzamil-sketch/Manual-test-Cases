const m=await import('/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'); const {sessCookie:c}=await m.login('admin');
const api=async(mt,p,b)=>{const r=await m.api(c,mt,p,b??undefined); return {status:r.status,body:r.body};};
const S=x=>JSON.stringify(x).slice(0,400);
const email='bilal.muzamil+sv14179@shopview.com';

const r=await api('POST','/api/register',{adminEmail:email,adminFirstName:'ZZ',adminLastName:'SV14179',companyName:'ZZAUTOTEST SV-14179 Org B '+(Date.now()%1000),workOrderStartNumber:1000});
console.log('register',r.status,S(r.body),email);
const l=await api('GET','/api/testing/invitation-link?email='+encodeURIComponent(email)); console.log('link',l.status,S(l.body));
