# ingestion-gateway

The front door of a payment-event automation system. It refuses forged and wrong-time requests.

## What it checks today
1. A request with no timestamp is refused.
2. A request with an unreadable timestamp gets 400. An old or future timestamp gets 401.
3. A request with a wrong signature is refused.

## Known gap
The same valid request sent twice within 5 minutes is accepted both times.
This is documented by an expected-failure test and will be fixed in Milestone 2 with a database.

## Planned
Store verified events, queue them, and notify staff with daily and monthly totals.

## Run the tests
Set the secret, then run pytest:

```
cd C:\Users\user\ingestion-gateway
.venv\Scripts\Activate.ps1
$env:WEBHOOK_SECRET = "abc"
pytest -q
```
