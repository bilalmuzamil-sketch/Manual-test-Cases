// Build at the end; the records made.
import { sa } from './sAlib.mjs'; const k = await sa('sA23'); await k.build(); k.log(Object.values(k.db).map(x => x.name || x.unit || x.hst).filter(Boolean)); await k.done();
