from fastapi import FastAPI, Request

app = FastAPI()


@app.post("/echo")
async def echo(request: Request):
    raw = await request.body()
    return {"bytes_received": len(raw)}
