# Ship To: what Chris's answers 50, 51 and review 18-20 (PRD v38) change in the tests, 23 Dec 2026

Sources: PRD v38 (Confluence 1044676610, 17:00 UTC), Ship To Questions page (50, 51), Ship To PRD Review page (18, 19, 20). All 495 live tests searched for every changed rule. Drafts: `DRAFTS-V38.json`. Nothing written to TMS.

| Answer | Rule | Tests |
|---|---|---|
| 50 message shows once | S5-E3 | new V38-1 (work order), V38-2 (part sale), V38-3 (Continue, developer only); C10007897 rewritten (developer only) |
| 51 completing a work order does not merge | S7-R10 | C10005890, C10007903 rewritten, hold off; new V38-6 (another customer's VIN); C10005674 one phrase |
| 18 line hidden only while it names the tax picked now | S4-R3 | new V38-7, V38-8, V38-9; C10007895 one phrase |
| 19 no Change Customer on an invoiced document | S8-N2, table | none: C10005699 and C10007904 already say it |
| 20 Add To Customer | S7-R10 | new V38-4, V38-5 |

Waiting for the next build: V38-1, V38-2, V38-3, V38-8, V38-9, C10007897. Testable on v26.52.0-4188232: C10005890, C10007903, V38-4, V38-5, V38-6, V38-7.

Checked and still right: C10005598, C10005600, C10005601, C10005817, C10005880, C10007815, C10007881, C10007882, C10007894, C10007896 (hint); C10005675, C10005679, C10005889, C10005891 (merge from Edit Asset); C10007825, C10007826, C10007827, C10007898 (their results stop at the message, which did not change).

## Coverage proof (Rule 155): what C10005890 and C10007903 no longer check
- "Merge keeps the Ship To": still C10005889. "Kept asset with none takes the edited asset's": still C10005675. "Kept asset keeps its own": still C10005891. "Merge from a work order": removed from the PRD by Chris (answer 51), and the opposite is now what the two tests check.

## To check on the build, not assumed
Completing a work order with ANOTHER customer's VIN and "Add To Customer": v38 says completing never merges. The app's code (read, not seen on screen) sends the same asset change that Edit Asset uses (`useVinDuplicateResolution.ts`, `writeVehicleVin`), which merges. V38-6 follows the PRD. If the build merges, it goes to Chris as a question once it has been seen on screen.

## Written 23 Dec 2026, 18:25 UTC
V38-1 = C10007910, V38-2 = C10007911, V38-3 = C10007912, V38-4 = C10007908, V38-5 = C10007909, V38-6 = C10007907, V38-7 = C10007913, V38-8 = C10007914, V38-9 = C10007915. The drafts for C10007903, C10005890 and C10007895 were NOT written (QA lead: the build verification session handles them; it retired C10005890).
