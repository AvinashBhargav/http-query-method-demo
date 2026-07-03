from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI(title="QUERY method demo")


@app.api_route("/query", methods=["QUERY"])
async def query_endpoint(request: Request):
    raw_body = await request.body()
    return JSONResponse(
        {
            "method": request.method,
            "body": raw_body.decode("utf-8", errors="replace"),
        }
    )


@app.get("/health")
async def health():
    return {"ok": True}
