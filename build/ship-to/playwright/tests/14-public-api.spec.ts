// Public API — 7 tests. The written set-up, steps and expected results are in ../cases/14-public-api.json; each sentence is carried out by its step definition in ../steps.
import { test } from '../fixtures/test.js'; import { cases, tms, written } from '../steps/suite.js';
const C = cases('14-public-api');

test('10005780 · Public API work order and invoice responses carry no Ship To @c10005780', tms(C['10005780']), written(C['10005780']));
test('10005781 · The Public API documentation has no Ship To field @c10005781', tms(C['10005781']), written(C['10005781']));
test('10005782 · Updating an asset through the Public API keeps its Ship To @c10005782', tms(C['10005782']), written(C['10005782']));
test('10005783 · A work order created through the Public API takes the default and its tax @c10005783', tms(C['10005783']), written(C['10005783']));
test('10005784 · A Public API work order on an asset takes the asset\'s Ship To @c10005784', tms(C['10005784']), written(C['10005784']));
test('10007814 · Deleting a saved address does not move an invoiced work order\'s API update time @c10007814', tms(C['10007814']), written(C['10007814']));
test('10007824 · Changing a work order\'s customer through the Public API resets its Ship To @c10007824', tms(C['10007824']), written(C['10007824']));
