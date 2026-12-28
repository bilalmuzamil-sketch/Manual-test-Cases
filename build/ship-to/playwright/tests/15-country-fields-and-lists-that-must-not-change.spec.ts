// Country fields and lists that must not change — 9 tests. The written set-up, steps and expected results are in ../cases/15-country-fields-and-lists-that-must-not-change.json; each sentence is carried out by its step definition in ../steps.
import { test } from '../fixtures/test.js'; import { cases, tms, written } from '../steps/suite.js';
const C = cases('15-country-fields-and-lists-that-must-not-change');

test('10005791 · In the Customer window typing after a country pick starts a new search @c10005791', tms(C['10005791']), written(C['10005791']));
test('10005792 · In the Vendor window typing after a country pick starts a new search @c10005792', tms(C['10005792']), written(C['10005792']));
test('10005793 · In the Location window typing after a country pick starts a new search @c10005793', tms(C['10005793']), written(C['10005793']));
test('10005794 · In the Remit To address window typing after a country pick starts a new search @c10005794', tms(C['10005794']), written(C['10005794']));
test('10005795 · In the Organization window typing after a country pick starts a new search @c10005795', tms(C['10005795']), written(C['10005795']));
test('10005796 · In the IBS Remit To window typing after a country pick starts a new search @c10005796', tms(C['10005796']), written(C['10005796']));
test('10005798 · The Work Orders list shows no Ship To @c10005798', tms(C['10005798']), written(C['10005798']));
test('10005799 · Board View and Tech View show no Ship To @c10005799', tms(C['10005799']), written(C['10005799']));
test('10005934 · The Customers list opens and searches with a customer that has a default Ship To @c10005934', tms(C['10005934']), written(C['10005934']));
