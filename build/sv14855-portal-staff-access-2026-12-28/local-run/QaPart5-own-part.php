<?php // goes after the setup block of the portal's own StaffAccessTest.php (not copied here: private code)
function qaClick($t, string $label, $record): void {
    auth()->logout(); session()->flush();
    $r = (new ImpersonateUser)->handle(new ActionFields(collect(), collect()), collect([$record]))->jsonSerialize();
    if (isset($r['danger'])) { fwrite(STDERR, "\n[$label]\n   REFUSED: ".$r['danger']."\n"); return; }
    $o = $t->get($r['redirect']->url); $who = auth()->user();
    if (! $who) { fwrite(STDERR, "\n[$label]\n   link answered ".$o->getStatusCode().", nobody signed in\n"); return; }
    $shop = Client::find(session('client_id'))?->name; $inv = $t->get('/invoices');
    fwrite(STDERR, "\n[$label]\n   OPENED as ".$who->name.' in '.$shop.'; invoices page '.$inv->getStatusCode().' '.($inv->getStatusCode()===200 ? json_encode(listedInvoiceNumbers($inv)) : 'closed').'; staff settings page '.$t->get('/admin/settings')->getStatusCode()."\n");
}
it('QA part 5', function (): void {
    config(['nova.domain' => 'nova.example.com']);
    $this->client->update(['name' => 'Shop A']); $this->otherClient->update(['name' => 'Shop B']); $this->user->update(['name' => 'Staff ST1']);
    $mode = getenv('QA_CASE');
    if ($mode === 'customer') {
        $u = User::factory()->create(['name' => 'Tia TwoShops', 'email' => 'tia@example.com']); $c = [];
        foreach ([STAFF_SHOP => STAFF_OWN_COMPANY, STAFF_OTHER_SHOP => '5b0f2c1e-7a34-4d8e-9c61-0f4e2a7b1c99'] as $shop => $co) {
            Customer::factory()->create(['id' => $co, 'client_id' => $shop]);
            $c[] = Contact::factory()->create(['client_id' => $shop, 'customer_id' => $co, 'user_id' => $u->id, 'email' => 'tia@example.com', 'has_portal_access' => true]);
            DB::connection('core_db')->table('customer')->insert(['id' => uuidToBytes((string) Str::uuid()), 'company_id' => uuidToBytes($co), 'email' => 'tia@example.com', 'has_portal_access' => true]);
        }
        qaClick($this, 'Active customer, clicked at Shop A', $c[0]); qaClick($this, 'Active customer, clicked at Shop B', $c[1]); qaClick($this, 'Active customer, clicked in Users', $u);
        foreach ($c as $x) { $x->update(['has_portal_access' => false]); }
        qaClick($this, 'Customer whose access is off at both shops', $c[0]->fresh());
    }
    if ($mode === 'staff') { createCoreStaff($this->staffId); qaClick($this, 'Active staff, not a customer', $this->user->fresh()); }
    if ($mode === 'off') { createCoreStaff($this->staffId, active: false); qaClick($this, 'Deactivated staff, not a customer', $this->user->fresh()); }
    if ($mode === 'deleted') { qaClick($this, 'Deleted staff, not a customer', $this->user->fresh()); }
    if ($mode === 'offcust') { createCoreStaff($this->staffId, active: false); ($this->addCustomerLogin)(); qaClick($this, 'Deactivated staff who is also a customer', $this->user->fresh()); }
    expect(true)->toBeTrue();
});
