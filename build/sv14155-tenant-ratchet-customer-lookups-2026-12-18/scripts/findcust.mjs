import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin'); await changeLocation(c,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const q=process.argv[2]; const r=await api(c,'GET','/api/customers/only-with-contacts?pagination[page]=1&pagination[rowsPerPage]=20&search='+encodeURIComponent(q)); const l=r.body.data?.collection||r.body.data||[];
for(const x of l){ const id=x.id||x.value; const v=(await api(c,'GET','/api/vehicles?company_id='+id)).body.data; const vl=v?.collection||v?.vehicles||v||[]; const ct=(await api(c,'GET',`/api/customers/${id}/contacts?pagination[page]=1&pagination[rowsPerPage]=5`)).body.data; const cl=ct?.collection||ct?.contacts||ct||[];
 console.log(id,x.name||x.label,'veh',vl.length,vl[0]?.id,'contacts',cl.length,cl[0]?.id); }
