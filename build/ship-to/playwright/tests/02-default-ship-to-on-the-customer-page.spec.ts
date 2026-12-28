// Default Ship To on the customer page — 13 tests. The written set-up, steps and expected results are in ../cases/02-default-ship-to-on-the-customer-page.json; each sentence is carried out by its step definition in ../steps.
import { test } from '../fixtures/test.js'; import { cases, tms, written } from '../steps/suite.js';
const C = cases('02-default-ship-to-on-the-customer-page');

test('10005552 · Customer page shows the default Ship To as one line with Change under it @c10005552', tms(C['10005552']), written(C['10005552']));
test('10005553 · The customer page Ship To line leaves out an empty Address 2 @c10005553', tms(C['10005553']), written(C['10005553']));
test('10005554 · Change opens the Ship To window with its help line and Save @c10005554', tms(C['10005554']), written(C['10005554']));
test('10005555 · Saving a new pick in the Ship To window changes the default with no toast @c10005555', tms(C['10005555']), written(C['10005555']));
test('10005556 · Saving This customer in the Ship To window removes the line @c10005556', tms(C['10005556']), written(C['10005556']));
test('10005557 · An address added in the Ship To window is dropped when closed without Save @c10005557', tms(C['10005557']), written(C['10005557']));
test('10005558 · An address added in the Ship To window is saved but not made default @c10005558', tms(C['10005558']), written(C['10005558']));
test('10005559 · The Ship To window closes at once when nothing changed @c10005559', tms(C['10005559']), written(C['10005559']));
test('10005560 · The Ship To window asks before closing after a new pick @c10005560', tms(C['10005560']), written(C['10005560']));
test('10005561 · A customer with saved addresses but no default shows no Ship To line @c10005561', tms(C['10005561']), written(C['10005561']));
test('10005562 · Without Customers Create & Edit the Ship To line shows without Change @c10005562', tms(C['10005562']), written(C['10005562']));
test('10005563 · Counter Sale\'s customer page shows no Ship To line @c10005563', tms(C['10005563']), written(C['10005563']));
test('10006532 · On a phone, Change shows on its own line under the Ship To address @c10006532', tms(C['10006532']), written(C['10006532']));
