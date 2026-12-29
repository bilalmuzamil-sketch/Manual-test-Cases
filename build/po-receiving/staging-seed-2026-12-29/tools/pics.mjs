// pictures: node pics.mjs <case>
import { runCase } from './caselib.mjs'; import fs from 'fs'; const R=JSON.parse(fs.readFileSync(new URL('./recs.json',import.meta.url)));
const parts=async(c,id)=>{ await c.go('/workorders/'+id,4500); await c.page.locator('.q-tab:has-text("Parts")').first().click(); await c.page.waitForTimeout(3000); };
const J={
 'PR-S1-53':async c=>{ await parts(c,'76ac98b7-d279-4979-a450-94c9ec43ab06'); await c.snap('S2-48296-early-ordered','Work order S2-48296, Parts tab: PR-S1-53 Early Part ordered (Awaiting)'); await parts(c,'7b620fe4-2f70-4f6c-b773-9ead9b1a4786'); await c.snap('S2-48297-late-ordered','Work order S2-48297, Parts tab: PR-S1-53 Late Part ordered (Awaiting)');
   await c.go('/parts/orders?search='+encodeURIComponent('PR-S1-53'),5000); await c.snap('purchase-orders','Purchase Orders searched for PR-S1-53: the two POs with their vendor, status and Created On'); },
 'PR-S1-133':async c=>{ await parts(c,R.quoted.wo); await c.snap('S2-76998-quoted-not-ordered','Work order S2-76998, Parts tab: PR-S1-133-BELT, $20.00, line approved, not ordered'); 
   const m=c.page.locator('button:has-text("more_vert")'); console.log('menus',await m.count()); await m.first().click(); await c.page.waitForTimeout(1000); console.log((await c.page.locator('.q-menu').last().innerText().catch(()=>'')).replace(/\n/g,'|')); await c.page.screenshot({path:'/tmp/claude-0/s/009377708766/scratchpad/pr29/menu.png'}); },
};
await runCase(process.argv[2],J[process.argv[2]],{asAdmin:true});
