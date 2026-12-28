// Work Order Log and Sales Tax report — 17 tests. The written set-up, steps and expected results are in ../cases/12-work-order-log-and-sales-tax-report.json; each sentence is carried out by its step definition in ../steps.
import { test } from '../fixtures/test.js'; import { cases, tms, written } from '../steps/suite.js';
const C = cases('12-work-order-log-and-sales-tax-report');

test('10005750 · Picking a Ship To writes a Ship To changed entry with both sides @c10005750', tms(C['10005750']), written(C['10005750']));
test('10005751 · A Ship To change that moves the tax also writes the tax entry @c10005751', tms(C['10005751']), written(C['10005751']));
test('10005752 · Change Customer resetting the Ship To writes the same log entries @c10005752', tms(C['10005752']), written(C['10005752']));
test('10005753 · Picking the same Ship To again writes nothing @c10005753', tms(C['10005753']), written(C['10005753']));
test('10005754 · A one-off Ship To change is logged like a saved one @c10005754', tms(C['10005754']), written(C['10005754']));
test('10005755 · The Sales Tax report shows a Ship To column right after Customer @c10005755', tms(C['10005755']), written(C['10005755']));
test('10005756 · The Sales Tax report spells out a US state in Ship To @c10005756', tms(C['10005756']), written(C['10005756']));
test('10005757 · The Sales Tax report sorts by Ship To both ways @c10005757', tms(C['10005757']), written(C['10005757']));
test('10005758 · The Sales Tax report export has Ship To after Customer, then Labor Total @c10005758', tms(C['10005758']), written(C['10005758']));
test('10005759 · The Work Order Log search finds a Ship To changed entry @c10005759', tms(C['10005759']), written(C['10005759']));
test('10005760 · An earlier invoice\'s credit row on the Sales Tax report has a blank Ship To @c10005760', tms(C['10005760']), written(C['10005760']));
test('10005896 · A new work order that starts on the default Ship To logs no Ship To change @c10005896', tms(C['10005896']), written(C['10005896']));
test('10005915 · A credit reversed today on an earlier invoice shows a blank Ship To row @c10005915', tms(C['10005915']), written(C['10005915']));
test('10006543 · Change Customer to a customer with own tax writes one tax change entry @c10006543', tms(C['10006543']), written(C['10006543']));
test('10006544 · Change Customer that leaves the Ship To unchanged writes no tax entry @c10006544', tms(C['10006544']), written(C['10006544']));
test('10006561 · The Sales Tax report search does not find an invoice by its Ship To city @c10006561', tms(C['10006561']), written(C['10006561']));
test('10008393 · Changing only the Ship To\'s phone writes a Ship To changed entry @c10008393', tms(C['10008393']), written(C['10008393']));
