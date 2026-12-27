from fastapi import FastAPI

app = FastAPI(title="BookingOps API", version="0.1.0")


@app.get("/health")
async def health_check():
    return {"status": "ok"}