const m=await import('/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'); const {sessCookie:c}=await m.login('admin');
const api=async(mt,p,b)=>{const r=await m.api(c,mt,p,b??undefined); return {status:r.status,body:r.body};};
for(const p of ['/api/iam/view-profile/','/api/staff/my-organizations','/api/organizations/my','/api/iam/organizations','/api/organizations']){ const r=await api('GET',p); console.log(p,r.status,JSON.stringify(r.body).slice(0,400)); }
