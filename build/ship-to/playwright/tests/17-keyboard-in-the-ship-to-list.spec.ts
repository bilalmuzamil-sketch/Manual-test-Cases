// Keyboard in the Ship To list — 1 tests. The written set-up, steps and expected results are in ../cases/17-keyboard-in-the-ship-to-list.json; each sentence is carried out by its step definition in ../steps.
import { test } from '../fixtures/test.js'; import { cases, tms, written } from '../steps/suite.js';
const C = cases('17-keyboard-in-the-ship-to-list');

test('10008145 · Pressing Enter in the Ship To list keeps the address already chosen @c10008145', tms(C['10008145']), written(C['10008145']));
