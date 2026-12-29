# Staging "before" pictures, 29 December 2026 (v26.52.4-487fd3d, Technician Production not there yet)
Location Staging Heavy Duty - 9919, computer time zone America/Edmonton, user Admin Shopview, last month (November) or as of 11/30/2026.
- All 21 reports, the two saved links and Internal Work Orders were taken again and compared with the pictures attached to the tests: nothing changed. 14 reports, the links and Internal Work Orders by their full text, A/R and A/P Aging Detail pixel by pixel, Technician Efficiency and Technician Utilization by all rows, Sales By Customer and Sales By Representative by their Totals rows, Timesheet Activities by its first rows and totals (59.61, 57.56, 2.05).
- The attached Timesheet Activities pictures are those of 25 Dec; the ones in `staging-before-2026-12-14/` are older (49.61) and must not be used.
- Only difference: the "days" column of Parts Velocity counts up by one each day. It is off the right edge of the attached pictures, so the test is not affected.
- So the attached pictures stay; nothing to replace.
- New: Part Sales list, lowest number first (all, Approved, Completed, Invoiced), used by https://tms.shopview.com/cases/10008667.
- My Timesheets has no page for this user there (404 page).
- The Part Sales list remembers sort and filter for the shared login; it was left with no filter, newest first.
Retake: `STAGING_SSO=<file> bash run_all.sh`, then `node shoot7.mjs`.
