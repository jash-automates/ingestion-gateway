import os
from fastapi import FastAPI, Request, HTTPException
from verify import verify_signature

SECRET = os.environ.get("WEBHOOK_SECRET")
if SECRET is None:
    raise RuntimeError("WEBHOOK_SECRET is not set")
app = FastAPI()

@app.post("/webhooks/orders")
async def receive_order(request: Request):
    raw = await request.body()
    signature = request.headers.get("X-Signature")
    if not verify_signature(SECRET, raw, signature):
        raise HTTPException(status_code=401)
    return {"status": "accepted"}