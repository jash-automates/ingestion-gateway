# ingestion-gateway

The front door of a payment-event automation system. It refuses forged and replayed  requests.

## What it checks today
1. A request with no timestamp is refused.
2. A request with an old or unreadable timestamp is refused.
3. A request with a wrong signature is refused.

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