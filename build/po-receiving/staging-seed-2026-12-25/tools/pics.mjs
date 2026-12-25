import { runCase, ST } from './caselib.mjs';
const R=k=>ST[k].records; const tab=async(c,n)=>{ const t=c.page.locator(`.q-tab:has-text("${n}")`); if(await t.count()){ await t.first().click(); await c.page.waitForTimeout(3000);} };
const wo=(k,what)=>async c=>{ await c.go('/workorders/'+R(k).workOrderId,6000); await tab(c,'Parts'); await c.snap('work-order-parts',what); };
const J={
 'PR-S15-S06':async c=>{ await c.go('/parts/part-sale/'+R('PR-S15-S06').partSaleId+'/part-requests',6000); await c.snap('part-sale-authorized','Part sale P2-3107 authorized (Approved), PR-S15-S06 Filter not ordered'); },
 'PR-TP-D-05':wo('PR-TP-D-05','Work order parts: PR-TP-D-05-A, quantity 3 at $25.00, not ordered'),
 'PR-TP-D-06':wo('PR-TP-D-06','Work order parts: PR-TP-D-06-REQ Requested, PR-TP-D-06-QUO Quoted, line awaiting approval'),
 'PR-TP-D-07':wo('PR-TP-D-07','Work order parts: PR-TP-D-07-A, no vendor, not ordered'),
 'PR-TP-D-08':async c=>{ await c.go('/order/'+R('PR-TP-D-08').orderId,6000); await c.snap('po-detail','PO with PR-TP-D-08-HOSE, 1 of 4 received by PR-TP-D-08 Receiver'); },
 'PR-A2-27':async c=>{ await wo('PR-A2-27','Work order parts: PR-A2-27 Filter, 2 received, 1 returned')(c); await c.go('/parts/returns',6000); await c.snap('returns','Returns: 1 PR-A2-27 Filter to go back to PR-A2-27 Vendor, no credit received'); },
 'PR-TP-D-11':async c=>{ await c.go('/parts',6000); await c.snap('parts-left-navigation','Parts with its left navigation'); await c.go('/parts/orders',6000); await c.snap('purchase-orders','Purchase Orders list'); await c.go('/order/'+R('PR-TP-D-11').orderId,6000); await c.snap('po-detail','PO for PR-TP-D-11 Vendor, 1 of 2 belts received'); await c.go('/parts/deliveries',6000); await c.snap('vendor-invoices','Vendor Invoices list'); },
};
for(const k of process.argv[2].split(',')) await runCase(k,J[k]);
