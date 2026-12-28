import * as S from './seedlib.mjs'; import fs from 'fs'; await S.sess(); const pm=await S.permMap(); console.log(Object.keys(pm).filter(k=>/part|invent|librar|vendor|catalog/i.test(k)).join(' '));
const P='/tmp/claude-0/s/009377708766/scratchpad/pr28/state.json'; const ST=JSON.parse(fs.readFileSync(P)); const codes=['vendorOrderManagementView','catalogInventoryView']; console.log(codes);
for(const k of ['PR-F5-3-30','PR-F5-3-31']){ const r=await S.role(k+' Role',codes,{sfd:true}); const t=await S.tester(k,'Tester',r.id); ST[k]={tester:t,records:{}}; console.log(k,JSON.stringify(t)); }
ST['PR-INV-074']={tester:{user_id:'ff7647bb-4314-45d5-9dcb-c0d1cc96a85a',name:'PR-INV-74 Tester'},records:{}}; for(const k of ['PR-S9-62','PR-S13-134','PR-F5-5-33']) ST[k]={tester:null,records:{}};
fs.writeFileSync(P,JSON.stringify(ST,null,1));
