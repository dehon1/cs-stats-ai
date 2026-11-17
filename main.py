from fastapi import FastAPI

from pandascore import get_upcoming_matches

app = FastAPI(title="CS Stats AI")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/matches/upcoming")
async def upcoming_matches():
    return await get_upcoming_matches()