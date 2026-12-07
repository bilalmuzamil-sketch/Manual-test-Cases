# Ship To: defect notes from Chris Ward's answers (7 Dec 2026)

Draft only. **Nothing is filed** (Rule 62: permission per ticket; Rule 94 admissibility gate). The coordinator asks the QA lead before any
ticket. In all three answers Chris wrote "Today ... please file it as a defect". **We have not observed any of these** (Rule 12): the build
Chris looked at is not named in his answers, and no Ship To QA branch is recorded in PROJECT-STATE.md. Before filing: (1) ask which build or
branch "today" means (Chris's prototype `origin/SV-13430-ship-to` is not production code, per the tech plan); (2) search Jira for an existing
ticket (Rule 110); (3) observe it once on that build with screenshots. Ticket shape if approved: Story Defect, parent = the owning story,
priority Medium, "relates to" the story.

## D-1 · Merging assets by editing a VIN overwrites or clears the kept asset's Ship To
- **Owning story:** SV-13633 (Story 7, Ship To on the asset); verification task SV-13853.
- **Where:** Edit Asset (the asset form), changing an asset's VIN to the VIN another asset of the same customer already has, which merges the two.
- **Symptom (Chris's words, answer 6):** "Today the asset-form path overwrites (and can clear) the kept asset's Ship To: please file it as a defect."
- **Expected (PRD v22 S7-R10):** "Merging two assets of one customer keeps the kept asset's Ship To; it takes the merged asset's only when it has none. This holds on all three merges: Merge on the asset page, editing an asset's VIN to one another asset has, and changing the VIN on a work order."
- **Cases that will catch it:** new ST-S7-20 (clear), new ST-S7-22 (overwrite; held on question 25 until we know which asset is kept).

## D-2 · Without 'Work orders → Create & Edit', the "Used before in [ZIP/Postal]" hint still shows
- **Owning story:** SV-13630 (Story 4, Tax on a Ship To address); verification task SV-13856.
- **Where:** Add Address window (from Edit Customer, the customer page "Ship To" window, the asset window or a document's Customer card), typed by a user whose role lacks 'Work orders → Create & Edit', for an address whose ZIP/Postal was used before with a Ship To tax.
- **Symptom (Chris's words, answer 7):** "No tax is pre-selected or saved, and the "Used before in [ZIP/Postal]" hint is hidden too. Today the hint still shows: please file it as a defect."
- **Expected (PRD v22 S4-N1):** "Without 'Work orders → Create & Edit', Taxes is disabled: no tax is pre-selected (S4-R2), the S4-R3 hint does not show, and no tax is saved."
- **Cases that will catch it:** new ST-S4-11 (hint); 10005606 (pre-select and save).

## D-3 · On printed documents the city line breaks inside the postal code
- **Owning story:** SV-13637 (Story 11, Ship To on printed documents); also the Bill To block (Bill To epic SV-12289, Bill To PRD v24 S8-R3a) — Chris: "Applies to both the Ship To and Bill To blocks on every printed document."
- **Where:** the address row of printed documents where the block is narrow (the design's modern and legacy invoice, estimate and part sale invoice pictures show "Kelowna, British Columbia V1X" on one line and "7K5" on the next).
- **Symptom (Chris's words, answer 14):** "Today the line breaks inside the postal code: please file it as a defect."
- **Expected (PRD v22 S11-R2):** "The ZIP/Postal never breaks across lines and stays with the State/Province; a long city line wraps before the State/Province or the ZIP/Postal. The Bill To block follows the same rule."
- **Open point before filing:** whether "today" means the design pictures, Chris's prototype, or a build (the design pictures show it; the design itself is not a build). Question 18 asks a related wording point.
- **Cases that will catch it:** 10005876 (released), 10005727, 10005858, 10005860, 10005861 (changed), new ST-D-79, ST-D-80, ST-D-81, ST-D-82.
