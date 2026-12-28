// Tax on a Ship To address — 25 tests. The written set-up, steps and expected results are in ../cases/04-tax-on-a-ship-to-address.json; each sentence is carried out by its step definition in ../steps.
import { test } from '../fixtures/test.js'; import { cases, tms, written } from '../steps/suite.js';
const C = cases('04-tax-on-a-ship-to-address');

test('10005597 · Taxes lists Default Tax Settings first, then the shop\'s taxes with rates @c10005597', tms(C['10005597']), written(C['10005597']));
test('10005598 · An address used before with a tax brings that tax pre-selected @c10005598', tms(C['10005598']), written(C['10005598']));
test('10005599 · A tax already picked is not replaced by the earlier tax @c10005599', tms(C['10005599']), written(C['10005599']));
test('10005600 · The same postal code on another street shows a gray Used before hint @c10005600', tms(C['10005600']), written(C['10005600']));
test('10005601 · No Used before hint shows for the tax that was pre-selected @c10005601', tms(C['10005601']), written(C['10005601']));
test('10005602 · Without Work orders Create & Edit the Taxes field is disabled @c10005602', tms(C['10005602']), written(C['10005602']));
test('10005603 · A deleted tax is not listed and its address shows Default Tax Settings @c10005603', tms(C['10005603']), written(C['10005603']));
test('10005604 · Saving a tax deleted in another tab is refused @c10005604', tms(C['10005604']), written(C['10005604']));
test('10005606 · Without Work orders Create & Edit a used address gets no tax @c10005606', tms(C['10005606']), written(C['10005606']));
test('10005880 · Without Work orders Create & Edit no Used before hint shows under Taxes @c10005880', tms(C['10005880']), written(C['10005880']));
test('10005881 · Without Work orders Create & Edit editing a taxed address keeps its tax @c10005881', tms(C['10005881']), written(C['10005881']));
test('10007815 · Edit Address keeps a saved Default Tax Settings and shows only the hint @c10007815', tms(C['10007815']), written(C['10007815']));
test('10007881 · No Used before hint when the pre-selected tax was used on two streets @c10007881', tms(C['10007881']), written(C['10007881']));
test('10007894 · Edit Address shows the Used before hint for the same street too @c10007894', tms(C['10007894']), written(C['10007894']));
test('10007895 · The Used before hint appears once the user picks another tax @c10007895', tms(C['10007895']), written(C['10007895']));
test('10007896 · A tax picked before typing the address stays, and the hint shows @c10007896', tms(C['10007896']), written(C['10007896']));
test('10007913 · The Used before line shows when it names another tax than the one filled in @c10007913', tms(C['10007913']), written(C['10007913']));
test('10007914 · The Used before line goes away when you pick the tax it names @c10007914', tms(C['10007914']), written(C['10007914']));
test('10007915 · Edit Address hides the Used before line while its own tax is the one named @c10007915', tms(C['10007915']), written(C['10007915']));
test('10008136 · A pre-selected tax stays when Save follows a postal code in small letters @c10008136', tms(C['10008136']), written(C['10008136']));
test('10008137 · A tax picked by hand stays when Save follows a postal code in small letters @c10008137', tms(C['10008137']), written(C['10008137']));
test('10008386 · A tax the app filled in changes when the address matches another job @c10008386', tms(C['10008386']), written(C['10008386']));
test('10008387 · A tax the app filled in is cleared when the address matches no job @c10008387', tms(C['10008387']), written(C['10008387']));
test('10008388 · The Used before line names the tax of the most recently updated job @c10008388', tms(C['10008388']), written(C['10008388']));
test('10008389 · The Used before line skips a deleted tax and names one that still exists @c10008389', tms(C['10008389']), written(C['10008389']));
