Part A only. This is the December 4 capture for comparison after the
Credit Terms rollout. It does not contain a post-release result.

**ShopView capture:** December 4, 2026, 07:56--07:57 PKT (UTC+05:00).

**ShopView staging:** Staging Heavy Duty - 9919; build v26.48.2-6dd4047,
confirmed as pre--Credit Terms.

**QuickBooks capture:** December 4, 2026, 08:12 PKT; company STAGING
Canada.

# Baseline totals

  -----------------------------------------------------------------------
  **View**                                              **Records**
  ----------------------------------------------------- -----------------
  QB Unexported: Customers                              3,867

  QB Unexported: Vendors                                959

  QB Unexported: Journal Entries                        104

  QuickBooks invoices                                   1,119
  -----------------------------------------------------------------------

# How to read the captures

QuickBooks Sales transactions was filtered to Invoices, all dates and
all statuses. The list had no Last modified or Last updated sort, so the
20 newest invoice dates were captured. The last-changed times came from
matching invoices in the QuickBooks Audit Log, which displayed times to
the minute without a row-level time zone.

ShopView dates and invoice statuses are reproduced as displayed.
"Today," "Yesterday," and "Due in 29 days" can change with time alone.
The Journal Entries tab shows User instead of Customer or Vendor.

The sandbox already contained test invoices named for Credit Terms.
Their names do not establish which feature build staging was running.
Nothing was exported or changed during the capture.

# QB Unexported: Customers

  -------------------------------------------------------------------------
  **Date**    **Type**        **No.**          **Customer**       **Error
                                                                  ref.**
  ----------- --------------- ---------------- ------------------ ---------
  Today       Invoice Create  P-2580           TestVT1            1

  Today       Invoice Create  P-2579           TestVT1            1

  Today       Invoice Create  P-2576           TestVT1            1

  Today       Invoice Create  P-2575           C154617 A          1
                                               1796291532722      

  Today       Invoice Create  P-2574           TestVT1            1

  Today       Invoice Create  P-2571           TestVT1            1

  Today       Invoice Create  P-2566           TestVT1            1

  Today       Invoice Create  P-2565           C154617 A          1
                                               1796287994133      

  Today       Invoice Create  P-2564           TestVT1            1

  Today       Invoice Create  P-2561           TestVT1            1

  Yesterday   Invoice Create  P-2557           C154617 A          1
                                               1796225529023      

  Yesterday   Invoice Create  P-2553           TestVT1            1

  Yesterday   Invoice Create  P-2552           C154617 A          1
                                               1796222690818      

  Yesterday   Invoice Create  P-2551           TestVT1            1

  Yesterday   Invoice Create  P-2548           TestVT1            1

  Yesterday   Invoice Create  S-42958          Test21226          1

  2 days ago  Invoice Create  P-2541           C154617 B          1
                                               1796147270888      

  2 days ago  Invoice Create  P-2540           C154617 A          1
                                               1796147270888      

  2 days ago  Invoice Create  P-2535           TestVT1            1

  2 days ago  Invoice Create  P-2530           TestVT1            1
  -------------------------------------------------------------------------

**Error 1:** Tax configuration is missing. Please ensure tax rates are
properly mapped in QuickBooks.

# QB Unexported: Vendors

  ---------------------------------------------------------------------------------
  **Date**    **Type**        **No.**                 **Vendor**          **Error
                                                                          ref.**
  ----------- --------------- ----------------------- ------------------- ---------
  Yesterday   Parts Receive   E2E-INV-1796215357710   ZZAUTOTEST Staged   1
                                                      Parts Vendor        

  Yesterday   Parts Receive   E2E-INV-1796215355973   ZZAUTOTEST Staged   1
                                                      Parts Vendor        

  Nov 30,     Parts Receive   E2E-INV-1796044719622   1-1ABC-New-Vendor   2
  2026                                                                    

  Nov 30,     Parts Receive   E2E-INV-1796044627060   E2E PS Tax Rep      1
  2026                                                Vendor              

  Nov 30,     Parts Receive   E2E-INV-1796044584902   E2E PS Tax Rep      1
  2026                                                Vendor              

  Nov 30,     Parts Receive   E2E-INV-1796044529825   E2E PS Tax Rep      1
  2026                                                Vendor              

  Nov 30,     Parts Receive   E2E-INV-1796044500063   E2E PS Tax Rep      1
  2026                                                Vendor              

  Nov 30,     Parts Receive   E2E-INV-1796044377178   E2E PS Tax Rep      1
  2026                                                Vendor              

  Nov 30,     Parts Receive   E2E-INV-1796044271228   E2E PS Tax Rep      1
  2026                                                Vendor              

  Nov 30,     Parts Receive   E2E-INV-1796044261622   E2E PS Tax Rep      1
  2026                                                Vendor              

  Nov 30,     Parts Receive   mudwo1-vb               1-1ABC-New-Vendor   2
  2026                                                                    

  Nov 26,     Parts Receive   PRD27-BIN-261126A       1-1ABC-New-Vendor   3
  2026                                                                    

  Nov 26,     Parts Receive   567565                  123 Cannabis        1
  2026                                                Forestlawn          

  Nov 25,     Parts Receive   1234567                                     4
  2026                                                                    

  Nov 25,     Parts Receive   ZZRETEST-INV-8736       ZZRETEST Vendor     2
  2026                                                SV8736              

  Nov 25,     Parts Receive   ZZRETEST-5444-INV       ZZ rt vendor        1
  2026                                                9879771             

  Nov 23,     Parts Receive   C44596-93780833         ZZAUTOTEST C44596   1
  2026                                                Wizard Receive      
                                                      Vendor              

  Nov 23,     Parts Receive   5654345                 4Refuel             1
  2026                                                                    

  Nov 23,     Parts Receive   1291900                 5 Star Truck Repair 2
  2026                                                                    

  Nov 23,     Parts Receive   QAAH-PSINV-1            5 Star Truck Repair 2
  2026                                                                    
  ---------------------------------------------------------------------------------

**Error 1:** Tax configuration is missing. Please ensure vendor tax rate
are properly mapped in QuickBooks.

**Error 2:** A QuickBooks account referenced by this transaction no
longer exists. Update the chart-of-accounts mapping in Bookkeeping
settings or restore the account in QuickBooks.

**Error 3:** Some items have no tax rate in QuickBooks. Add the missing
tax rates, then retry.

**Error 4:** Bill with Bill no. \'1234567\' already exists on
QuickBooks.

# QB Unexported: Journal Entries

  -------------------------------------------------------------------------
  **Date**    **Type**        **No.**          **User**           **Error
                                                                  ref.**
  ----------- --------------- ---------------- ------------------ ---------
  Nov 30,     Work Order      SV-62728         Parth Fadadu       1
  2026        Create                                              

  Nov 30,     Work Order      SV-62735         Mudassir Qamar     1
  2026        Reverse                                             

  Nov 30,     Work Order      SV-62721         Mudassir Qamar     1
  2026        Reverse                                             

  Nov 25,     Work Order      SV-62716         Admin Shopview     1
  2026        Reverse                                             

  Nov 25,     Work Order      SV-62713         Admin Shopview     1
  2026        Reverse                                             

  Nov 25,     Work Order      SV-62711         Admin Shopview     1
  2026        Reverse                                             

  Nov 25,     Work Order      SV-62709         Admin Shopview     1
  2026        Reverse                                             

  Nov 25,     Work Order      SV-62707         Admin Shopview     1
  2026        Reverse                                             

  Nov 18,     Manual          SV-62692         Vladimir Tomovic   1
  2026        Adjustment                                          

  Nov 14,     Manual          SV-62636         Admin Shopview     1
  2026        Adjustment                                          

  Nov 12,     Work Order      SV-62627         Admin Shopview     1
  2026        Reverse                                             

  Nov 12,     Work Order      SV-62625         Admin Shopview     1
  2026        Reverse                                             

  Nov 12,     Manual          SV-62622         Admin Shopview     1
  2026        Adjustment                                          

  Nov 11,     Manual          SV-62384         Admin Shopview     1
  2026        Adjustment                                          

  Nov 11,     Manual          SV-62373         Admin Shopview     1
  2026        Adjustment                                          

  Nov 11,     Manual          SV-62372         Admin Shopview     1
  2026        Adjustment                                          

  Nov 11,     Manual          SV-62371         Admin Shopview     1
  2026        Adjustment                                          

  Nov 11,     Manual          SV-62370         Admin Shopview     1
  2026        Adjustment                                          

  Nov 11,     Manual          SV-62369         Admin Shopview     1
  2026        Adjustment                                          

  Nov 11,     Manual          SV-62368         Admin Shopview     1
  2026        Adjustment                                          
  -------------------------------------------------------------------------

**Error 1:** A QuickBooks account referenced by this transaction no
longer exists. Update the chart-of-accounts mapping in Bookkeeping
settings or restore the account in QuickBooks.

# QuickBooks invoices: first 20 by invoice date

  -----------------------------------------------------------------------------------
  **Invoice   **Customer**        **Date¹**   **Amount**   **Status**   **Last
  no.**                                                                 changed²**
  ----------- ------------------- ----------- ------------ ------------ -------------
  S2-43178    Test-SV-11638       3/12/26     \$262.50     Due in 29    Dec 3, 10:45
              Customer A                                   days         p.m.

  S2-43175    Test Vtech          3/12/26     \$1,015.34   Paid         Dec 3, 8:02
                                                                        p.m.

  S2-43174    SBR E2E             3/12/26     \$262.50     Due on       Dec 3, 4:53
              CO-MX7HVXDHNXL                               3/12/26      p.m.

  S2-43173    SBR E2E             3/12/26     \$1,116.15   Due on       Dec 3, 4:51
              CO-MX7HUCTMYN8                               3/12/26      p.m.

  S2-43172    SBR E2E             3/12/26     \$1,116.15   Due on       Dec 3, 4:49
              CO-MX7HSGY1NB5                               3/12/26      p.m.

  S2-43160    SV test             3/12/26     \$2,383.62   Paid         Dec 3, 4:29
                                                                        p.m.

  S2-43171    SBR E2E             3/12/26     \$262.50     Due on       Dec 3, 3:14
              CO-MX7ECEZAV6C                               3/12/26      p.m.

  S2-43170    SBR E2E             3/12/26     \$1,116.15   Due on       Dec 3, 3:12
              CO-MX7EB3MW32J                               3/12/26      p.m.

  S2-43169    SBR E2E             3/12/26     \$1,116.15   Due on       Dec 3, 3:11
              CO-MX7EA35MI2U                               3/12/26      p.m.

  S2-43168    SBR E2E             3/12/26     \$1,116.15   Due on       Dec 3, 3:10
              CO-MX7E8LTY2QM                               3/12/26      p.m.

  S2-43167    Mudassir NoRep 6    3/12/26     \$173.98     Due on       Dec 3, 3:09
              mx7e7jw1                                     3/12/26      p.m.

  S2-43166    Mudassir NoRep 5    3/12/26     \$173.98     Due on       Dec 3, 3:08
              mx7e6rtf                                     3/12/26      p.m.

  S2-43165    SBR E2E             3/12/26     \$278.98     Due on       Dec 3, 3:08
              CO-MX7E5Y6N3XX                               3/12/26      p.m.

  S2-43164    SBR E2E             3/12/26     \$215.98     Due on       Dec 3, 3:07
              CO-MX7E4OD54D7                               3/12/26      p.m.

  S2-43163    SBR E2E             3/12/26     \$278.98     Due on       Dec 3, 3:07
              CO-MX7E49I4ZAM                               3/12/26      p.m.

  S2-43162    SBR E2E             3/12/26     \$215.98     Due on       Dec 3, 3:05
              CO-MX7E2S8V7G8                               3/12/26      p.m.

  S2-43161    SBR E2E             3/12/26     \$278.98     Due on       Dec 3, 3:05
              CO-MX7E2DUJ62P                               3/12/26      p.m.

  S2-43158    SBR E2E             3/12/26     \$173.98     Due on       Dec 3, 3:04
              CO-MX7E1887Y7R                               3/12/26      p.m.

  S2-43144    Mudassir            3/12/26     \$58.01      Due in 29    Dec 3, 3:04
                                                           days         p.m.

  S2-43157    SBR E2E             3/12/26     \$215.98     Due on       Dec 3, 3:04
              CO-MX7E0MUQ4G1                               3/12/26      p.m.
  -----------------------------------------------------------------------------------

¹ Dates are shown as day/month/year. ² Last-changed times are as
displayed in the QuickBooks Audit Log.

# Screenshot 1: ShopView Customers

![](media/image1.jpg){width="6.5in" height="4.466052055993001in"}

December 4, 2026, 07:56--07:57 PKT; 3,867 records.

# Screenshot 2: ShopView Vendors

![](media/image2.jpg){width="6.5in" height="4.466052055993001in"}

December 4, 2026, 07:56--07:57 PKT; 959 records.

# Screenshot 3: ShopView Journal Entries

![](media/image3.jpg){width="6.5in" height="4.466052055993001in"}

December 4, 2026, 07:56--07:57 PKT; 104 records.

# Screenshot 4: QuickBooks invoice filters

![](media/image4.jpg){width="6.5in" height="4.4636832895888015in"}

December 4, 2026, 08:12 PKT; Invoices, all dates, all statuses.

# Screenshot 5: QuickBooks invoice total

![](media/image5.jpg){width="6.5in" height="4.4636832895888015in"}

December 4, 2026, 08:12 PKT; 1,119 invoices.
