import os
import time

from fastapi import FastAPI, HTTPException, Request

from verify import verify_signature

SECRET = os.environ.get("WEBHOOK_SECRET")
if SECRET is None:
    raise RuntimeError("WEBHOOK_SECRET is not set")
app = FastAPI()


@app.post("/webhooks/orders")
async def receive_order(request: Request):
    raw = await request.body()
    signature = request.headers.get("X-Signature")
    timestamp = request.headers.get("X-Timestamp")
    if timestamp is None:
        raise HTTPException(status_code=401)
    try:
        ts = int(timestamp)
    except ValueError:
        raise HTTPException(status_code=400)
    now = int(time.time())
    if abs(now - ts) > 300:
        raise HTTPException(status_code=401)

    if not verify_signature(SECRET, timestamp, raw, signature):
        raise HTTPException(status_code=401)
    return {"status": "accepted"}
