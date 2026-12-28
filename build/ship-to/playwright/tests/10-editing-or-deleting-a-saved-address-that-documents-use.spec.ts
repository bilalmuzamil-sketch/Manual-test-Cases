// Editing or deleting a saved address that documents use — 25 tests. The written set-up, steps and expected results are in ../cases/10-editing-or-deleting-a-saved-address-that-documents-use.json; each sentence is carried out by its step definition in ../steps.
import { test } from '../fixtures/test.js'; import { cases, tms, written } from '../steps/suite.js';
const C = cases('10-editing-or-deleting-a-saved-address-that-documents-use');

test('10005714 · Editing an address one open work order uses asks to update it @c10005714', tms(C['10005714']), written(C['10005714']));
test('10005715 · The update question counts work orders, estimates and part sales in order @c10005715', tms(C['10005715']), written(C['10005715']));
test('10005716 · The update question names only the kinds present @c10005716', tms(C['10005716']), written(C['10005716']));
test('10005717 · Just The Saved Address leaves open documents on their old copy @c10005717', tms(C['10005717']), written(C['10005717']));
test('10005718 · Update All changes every open document but never an invoiced one @c10005718', tms(C['10005718']), written(C['10005718']));
test('10005719 · Update All moves the tax only where it was the address\'s old tax @c10005719', tms(C['10005719']), written(C['10005719']));
test('10005720 · Update All writes a Work Order Log entry on each updated work order @c10005720', tms(C['10005720']), written(C['10005720']));
test('10005721 · Deleting a saved address leaves each document its copy as a one-off @c10005721', tms(C['10005721']), written(C['10005721']));
test('10005722 · Deleting the customer\'s default leaves the customer with no default @c10005722', tms(C['10005722']), written(C['10005722']));
test('10005723 · A document at a location the user cannot reach keeps the old address @c10005723', tms(C['10005723']), written(C['10005723']));
test('10005724 · When no listed document can be edited Update All is hidden @c10005724', tms(C['10005724']), written(C['10005724']));
test('10005725 · Editing an address no open document uses saves without asking @c10005725', tms(C['10005725']), written(C['10005725']));
test('10005726 · Editing a used address from a work order card asks to update @c10005726', tms(C['10005726']), written(C['10005726']));
test('10006562 · Deleting a saved address leaves an invoiced work order and its invoice unchanged @c10006562', tms(C['10006562']), written(C['10006562']));
test('10007816 · A work order keeps its Ship To name after Just The Saved Address renames it @c10007816', tms(C['10007816']), written(C['10007816']));
test('10007847 · The update question lists the documents you can\'t edit first @c10007847', tms(C['10007847']), written(C['10007847']));
test('10007848 · More than 10 documents show the first 10 and a blue Show all link @c10007848', tms(C['10007848']), written(C['10007848']));
test('10007849 · Exactly 10 documents are all listed, with no Show all link @c10007849', tms(C['10007849']), written(C['10007849']));
test('10007850 · Update All is refused when more than 500 documents use the address @c10007850', tms(C['10007850']), written(C['10007850']));
test('10007851 · Update All still works with exactly 500 documents @c10007851', tms(C['10007851']), written(C['10007851']));
test('10007883 · A document you can\'t edit is in the first 10 even when it was made last @c10007883', tms(C['10007883']), written(C['10007883']));
test('10007884 · The update question starts with 10 documents again each time it opens @c10007884', tms(C['10007884']), written(C['10007884']));
test('10007899 · The 500 limit shows at once from Edit Customer too @c10007899', tms(C['10007899']), written(C['10007899']));
test('10007901 · Two addresses saved together each have their own limit of 500 @c10007901', tms(C['10007901']), written(C['10007901']));
test('10008140 · Update All brings the new tax when the address\'s old tax was deleted @c10008140', tms(C['10008140']), written(C['10008140']));
