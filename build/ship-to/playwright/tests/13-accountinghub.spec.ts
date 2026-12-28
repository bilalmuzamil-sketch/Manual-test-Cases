// AccountingHub — 3 tests. The written set-up, steps and expected results are in ../cases/13-accountinghub.json; each sentence is carried out by its step definition in ../steps.
import { test } from '../fixtures/test.js'; import { cases, tms, written } from '../steps/suite.js';
const C = cases('13-accountinghub');

test('10005773 · An invoice whose tax came from the Ship To reaches AccountingHub with it @c10005773', tms(C['10005773']), written(C['10005773']));
test('10005774 · AccountingHub receives no Ship To address @c10005774', tms(C['10005774']), written(C['10005774']));
test('10005775 · AccountingHub manual invoices have no Ship To @c10005775', tms(C['10005775']), written(C['10005775']));
