// round.ts — which round is run: where the tests' text, the made records and the results are (env TP_ROUND=final1: final/cases.json, /tmp/claude-0/tp/final/…); without it everything stays as in the run of 27/28 Dec.
import * as DT from './data.js'; import { special, type Sp } from './special.js'; import { special2 } from './special2.js'; import { special3 } from './special3.js'; import { staging } from '../staging/e2e/special-stg.js'; import fs from 'fs';
import { limit } from './onhold-limit.js'; Object.assign(special, process.env.TP_ROUND ? limit : {});
const HERE = __dirname; Object.assign(special, special2);
export const ROUND = process.env.TP_ROUND || ''; export const CASES = process.env.TP_CASES || (ROUND ? HERE + '/../final/cases.json' : HERE + '/../cases.json'); if (ROUND) for (const [k, v] of Object.entries({ ...special3, ...staging })) special[k] = v;
export const BASE = ROUND ? `/tmp/claude-0/tp/final/${ROUND}` : '/tmp/claude-0/tp'; export const MADE = process.env.TP_MADE || BASE + '/made'; fs.mkdirSync(MADE, { recursive: true });
/** The tests ask for locations of their own ("TP-S5-30 Location-A"); all of them use the same standing locations of the test site. */
export const standing = (t: string) => t.replace(/TP-(?:S\d+|D|INV)-\d+ Location-([ABC])/g, 'TP Location-$1');
export const all = (): DT.Case[] => JSON.parse(standing(fs.readFileSync(CASES, 'utf8')));
/** Every attempt makes its own records: letters after the number ("TP-S4-9fa Ana"); the final round starts with "f" so that no name of an earlier run comes back. */
export const nextTag = (id: string) => { const f = `${MADE}/${id}.n`; const n = (fs.existsSync(f) ? Number(fs.readFileSync(f, 'utf8')) : ROUND ? -1 : 9) + 1; fs.writeFileSync(f, String(n)); const L = (k: number) => String.fromCharCode(97 + k); return ROUND ? 'f' + (n < 26 ? L(n) : L(Math.floor(n / 26) - 1) + L(n % 26)) : n < 26 ? L(n) : L(Math.floor(n / 26) - 1) + L(n % 26); };
export const named = (c: DT.Case, tag: string): DT.Case => JSON.parse(JSON.stringify(c).replace(/\b(TP-(?:S\d+-\d+|INV-\d+|D-\d+))(?![\w-]*Location)/g, '$1' + tag));
/** The column choice written inside a longer sentence, said once more the way steps.ts reads it. */
const columns = (c: DT.Case): DT.Case => { const t = c.pre.join('\n'); const add = /with every column turned on in Column Selection/.test(t) ? ['Make sure every column is turned on in Column Selection.'] : /Column Selection showing every default column and Billed Labor Rate/.test(t) ? ['Make sure Billed Labor Rate is shown (Column Selection).'] : []; return add.length ? { ...c, pre: [...c.pre, ...add] } : c; };
export const words = (c0: DT.Case, sp: Sp, loc = 'TP Main'): DT.Case => JSON.parse(JSON.stringify(words0(c0, sp)).replace(/§A/g, loc).replace(/§B/g, loc + '-B').replace(/§E/g, loc.replace(/^TP F/, 'TP E')));
const words0 = (c0: DT.Case, sp: Sp): DT.Case => columns(/^(10006274|10008052|10008053)$/.test(c0.id) ? JSON.parse(JSON.stringify(c0).replace(/TP Location-A/g, 'TP Location-East').replace(/TP Location-B/g, 'TP Location-West')) : sp.sub ? JSON.parse(sp.sub.reduce((t: string, [r, w]: any) => t.replace(r, w), JSON.stringify(c0))) : c0);
/** The set-up of a test as data (nothing is made): what 10-run makes, and what the offline check reads. */
export const setup = (c: DT.Case, sp: Sp, loc: string): DT.Data => { const D = sp.raw ? DT.empty() : DT.read(c, loc); if (sp.data) sp.data(D, loc, c); D.open = D.open.filter((l) => !(sp.pre || []).some((r) => r.test(l))); return D; };
export { special }; export const special3Ids = Object.keys(special3);
import { specialDelete } from './onhold-delete.js'; if (ROUND) Object.assign(special, specialDelete);
