// Puts the Admin quick-login user's server-side location back on its default (Staging Heavy Duty - 9919).
import { login, changeLocation } from './lib.mjs';
const { sessCookie } = await login('admin');
console.log((await changeLocation(sessCookie, 'b3c8c820-f815-4cf1-8938-10956c5ee71a', 'America/Edmonton')).status);
