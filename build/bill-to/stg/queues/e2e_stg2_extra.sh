run stg2-verify-a2 tests/zz-verify-a2.spec.ts --output=/tmp/claude-0/out/stg2-verify-a2
run stg2-06-c10005322 tests/06-change-customer.spec.ts --grep @c10005322 --output=/tmp/claude-0/out/stg2-06-c10005322
run stg2-07-c10006523 tests/07-invoicing-to-the-bill-to.spec.ts --grep @c10006523 --output=/tmp/claude-0/out/stg2-07-c10006523
BT_WORKPLACE="Staging Heavy Duty" run stg2-08-heavyduty tests/08-documents-address-row.spec.ts --output=/tmp/claude-0/out/stg2-08-heavyduty
run stg2-09 tests/09-invoice-email.spec.ts --grep "@c10000768|@c10005177" --output=/tmp/claude-0/out/stg2-09
run stg2-14 tests/14-asset-work-orders-tab.spec.ts --grep @c10000813 --output=/tmp/claude-0/out/stg2-14
run stg2-20 tests/20-totals-and-balances.spec.ts --grep @c10005183 --output=/tmp/claude-0/out/stg2-20
BT_WORKPLACE="Staging Heavy Duty" run stg2-24-remit tests/24-design.spec.ts --grep "@c10005388|@c10005392|@c10005393|@c10005396" --output=/tmp/claude-0/out/stg2-24-remit
run stg2-24-assettab tests/24-design.spec.ts --grep "@c10005416|@c10005418|@c10005432" --output=/tmp/claude-0/out/stg2-24-assettab
run stg2-22-c10000882 tests/22-what-must-not-change.spec.ts --grep @c10000882 --output=/tmp/claude-0/out/stg2-22-c10000882
run stg2-17 tests/17-accountinghub.spec.ts --grep "@c10000852|@c10000848|@c10000850" --output=/tmp/claude-0/out/stg2-17
run stg2-22-rep-sbc tests/22-what-must-not-change.spec.ts --grep "@c10005353|@c10005195" --output=/tmp/claude-0/out/stg2-22-rep-sbc
BT_NOQB_LOCATION="Staging Lethbridge" run stg2-16 tests/16-quickbooks.spec.ts --grep @c10000845 --output=/tmp/claude-0/out/stg2-16
BT_PUBLIC_API_KEY=$(cat /tmp/svapi/staging-key) run stg2-19 tests/19-public-api.spec.ts --output=/tmp/claude-0/out/stg2-19
TZ=America/Edmonton BT_DPR=2 BT_WORKPLACE="Staging Heavy Duty" run stg2-relday-309188v5b --config ../stg/relday/relday.config.ts --grep @i309188v5
run stg2-01-c10000631 tests/01-saved-default-bill-to.spec.ts --grep @c10000631 --output=/tmp/claude-0/out/stg2-01-c10000631
run stg2-03-c10000671 tests/03-bill-to-on-job-customer-card.spec.ts --grep @c10000671 --output=/tmp/claude-0/out/stg2-03-c10000671
run stg2-05-nosfd tests/05-locked-bill-to.spec.ts --grep "@c10000709|@c10005315" --output=/tmp/claude-0/out/stg2-05-nosfd
run stg2-verify-a2b tests/zz-verify-a2b.spec.ts --output=/tmp/claude-0/out/stg2-verify-a2b
run stg2-02-c10000650 tests/02-bill-invoices-to-in-customer-windows.spec.ts --grep @c10000650 --output=/tmp/claude-0/out/stg2-02-c10000650
run stg2-07-c10006523b tests/07-invoicing-to-the-bill-to.spec.ts --grep @c10006523 --output=/tmp/claude-0/out/stg2-07-c10006523b
run stg2-09b tests/09-invoice-email.spec.ts --grep "@c10000768|@c10005177" --output=/tmp/claude-0/out/stg2-09b
BT_WORKPLACE="Staging Heavy Duty" run stg2-08b tests/08-documents-address-row.spec.ts --grep "@c10000755|@c10005175" --output=/tmp/claude-0/out/stg2-08b
