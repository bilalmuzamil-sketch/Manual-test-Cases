// Which Ship To a new document starts with — 23 tests. The written set-up, steps and expected results are in ../cases/08-which-ship-to-a-new-document-starts-with.json; each sentence is carried out by its step definition in ../steps.
import { test } from '../fixtures/test.js'; import { cases, tms, written } from '../steps/suite.js';
const C = cases('08-which-ship-to-a-new-document-starts-with');

test('10005680 · A new work order takes the asset\'s Ship To over the customer\'s default @c10005680', tms(C['10005680']), written(C['10005680']));
test('10005681 · A new work order on an asset with no Ship To takes the customer\'s default @c10005681', tms(C['10005681']), written(C['10005681']));
test('10005683 · With no asset Ship To and no default a new work order is This customer @c10005683', tms(C['10005683']), written(C['10005683']));
test('10005684 · A default Ship To filled in on a new work order brings its tax @c10005684', tms(C['10005684']), written(C['10005684']));
test('10005685 · An asset\'s Ship To filled in on a new work order brings its tax @c10005685', tms(C['10005685']), written(C['10005685']));
test('10005686 · A new part sale takes the customer\'s default and its tax @c10005686', tms(C['10005686']), written(C['10005686']));
test('10005687 · New Work Order shows no Ship To field @c10005687', tms(C['10005687']), written(C['10005687']));
test('10005688 · New Part Sale shows no Ship To field @c10005688', tms(C['10005688']), written(C['10005688']));
test('10005689 · A work order made from an appointment starts on the default @c10005689', tms(C['10005689']), written(C['10005689']));
test('10005690 · A work order made from a due maintenance service starts on the asset\'s Ship To @c10005690', tms(C['10005690']), written(C['10005690']));
test('10005691 · A work order made from an inspection starts on the default @c10005691', tms(C['10005691']), written(C['10005691']));
test('10005692 · Change Customer resets the Ship To to the new customer\'s default and tax @c10005692', tms(C['10005692']), written(C['10005692']));
test('10005693 · Change Customer to a customer with no default resets to This customer @c10005693', tms(C['10005693']), written(C['10005693']));
test('10005694 · Changing only the contact keeps the Ship To and its tax @c10005694', tms(C['10005694']), written(C['10005694']));
test('10005695 · Change Customer on a part sale moved to Counter Sale resets to This customer @c10005695', tms(C['10005695']), written(C['10005695']));
test('10005696 · Splitting a work order copies its Ship To and tax to the new one @c10005696', tms(C['10005696']), written(C['10005696']));
test('10005697 · Splitting a part sale copies its Ship To to the new part sale @c10005697', tms(C['10005697']), written(C['10005697']));
test('10005699 · An invoiced work order has no Change Customer until its invoice is reversed @c10005699', tms(C['10005699']), written(C['10005699']));
test('10005700 · A default whose tax was deleted brings no tax @c10005700', tms(C['10005700']), written(C['10005700']));
test('10006560 · Splitting a work order with a hand-picked tax gives the new one the Ship To tax @c10006560', tms(C['10006560']), written(C['10006560']));
test('10007904 · An invoiced part sale has no Change Customer @c10007904', tms(C['10007904']), written(C['10007904']));
test('10008131 · Change Customer to a default Ship To whose tax was deleted uses the usual tax @c10008131', tms(C['10008131']), written(C['10008131']));
test('10008144 · Splitting a part sale gives the new one the Ship To\'s tax too @c10008144', tms(C['10008144']), written(C['10008144']));
