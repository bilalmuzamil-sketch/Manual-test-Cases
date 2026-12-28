// Checks sent straight to the server — 8 tests. The written set-up, steps and expected results are in ../cases/16-checks-sent-straight-to-the-server.json; each sentence is carried out by its step definition in ../steps.
import { test } from '../fixtures/test.js'; import { cases, tms, written } from '../steps/suite.js';
const C = cases('16-checks-sent-straight-to-the-server');

test('10005550 · Saving a Ship To address on Counter Sale is refused @c10005550', tms(C['10005550']), written(C['10005550']));
test('10005594 · An address saved before the checks opens with State/Province empty @c10005594', tms(C['10005594']), written(C['10005594']));
test('10005595 · An address saved without a country opens in Canada or United States @c10005595', tms(C['10005595']), written(C['10005595']));
test('10005596 · The server refuses an incomplete address with its own messages @c10005596', tms(C['10005596']), written(C['10005596']));
test('10005605 · Setting a Ship To tax without the permission is refused @c10005605', tms(C['10005605']), written(C['10005605']));
test('10005677 · Pointing an asset at another customer\'s address is refused @c10005677', tms(C['10005677']), written(C['10005677']));
test('10005678 · Without Customers Create & Edit no address can be added from an asset @c10005678', tms(C['10005678']), written(C['10005678']));
test('10007825 · Continue in the discount window waits for a Ship To change still saving @c10007825', tms(C['10007825']), written(C['10007825']));
