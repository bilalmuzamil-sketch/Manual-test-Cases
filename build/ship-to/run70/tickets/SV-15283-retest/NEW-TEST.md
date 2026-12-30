# Proposed new test (SV-15283), waits for the QA lead's yes; folder "The Ship To list and copying another customer's address" (section 10000176), run 70, reference SV-13632, S6-R1, SV-15283

**Title:** On a slow computer the Ship To list still shows every saved address

**Set-up**
- Sign in as a user whose role has 'Customers → View' and 'Work orders → Create & Edit'.
- Use the Chrome browser on a computer.
- Have a customer with two saved Ship To addresses (for example "Lake Yard" and "River Yard").
- Have an Estimate work order for this customer whose Ship To is the first of the two addresses, A to Z.
- Have an Estimate part sale for this customer whose Ship To is the same address.

**Steps and expected results**
1. Open the work order (type its number in the search box at the top of the page and click its row in the results). If a "New Line" window opens by itself, close it with its X. → The work order opens. Ship To on the Customer card shows the first address.
2. Press F12, click "Console", paste this line and press Enter: `const r = requestAnimationFrame.bind(window); window.requestAnimationFrame = f => setTimeout(() => r(f), 600);` If Chrome refuses to paste, type allow pasting, press Enter and paste again. → The line is accepted without a red error. Until the page is loaded again, the browser is as slow as on a very busy computer.
3. Click the "Ship To" field on the Customer card and wait 4 seconds. → The first row is the customer with "This customer" under it. Both saved addresses are listed under it, A to Z. "Add Address" is the last row.
4. Press Escape and click the "Ship To" field again. → The same rows show.
5. Open the part sale (type its number in the search box and click its row), then press F5. If an "Add Part" window opens by itself, close it with its X. → The part sale opens. Ship To on the Customer card shows the first address.
6. Paste the line of step 2 into the Console again and press Enter. → The line is accepted without a red error.
7. Click the "Ship To" field on the Customer card and wait 4 seconds. → Both saved addresses are listed, A to Z, and "Add Address" is the last row.

Tried 30 Dec 2026: with the fix (sv15283) every step as written; without it (sv13755) steps 3 and 7 fail.
