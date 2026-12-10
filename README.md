# ingestion-gateway

The front door of a payment-event automation system. It refuses forged and wrong-time requests.

## What it checks today
1. A request with no timestamp is refused.
2. A request with an unreadable timestamp gets 400. An old or future timestamp gets 401.
3. A request with a wrong signature is refused.
4. Rejects a ticket whose seal was already used, with status 409.

## Known limitation
Tests share one notebook file (tickets.db). They pass because the clock changes between runs.
Planned: give each test its own empty notebook.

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
