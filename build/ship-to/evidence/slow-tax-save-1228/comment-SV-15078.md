(draft comment for SV-15078; NOT posted: the QA lead chose no comment, 28 Dec 2026)

The same slow refresh also shows in Edit Customer, not only on the work order. Measured on Staging on 28 Dec 2026, with several automated tests running at the same time:

1. 578 taxes in the company: Save in Edit Customer took 51.6 seconds (09:20 UTC, v26.52.3-2d406f1).
2. 301 taxes: 32.7 seconds (10:26 UTC, v26.52.3-11911a6), picture below.
3. About 280 taxes, a quiet moment: 2.6 and 8.8 seconds (09:40 to 09:44 UTC).

So the time grows with the number of taxes and with the number of people saving at the same moment.

Steps: Customers > open a customer with a saved Ship To address > edit icon > Ship To > pencil on the address > change Address 1 > Save > Save in Edit Customer.

Please note for checking the fix: many of the taxes on Staging were made by QA's automated tests, and about 310 of them were deleted on 28 Dec. Staging can therefore look fast before the fix is there. QA will create several hundred taxes again before checking it.
