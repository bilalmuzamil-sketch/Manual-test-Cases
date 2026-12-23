// Is the QuickBooks sign-in alive: opens the company's home page, reads nothing else. CO = company name.
import { qb } from './qb.mjs'; const q = await qb('qb8', process.env.CO || 'QA 1 CA'); await q.done();
