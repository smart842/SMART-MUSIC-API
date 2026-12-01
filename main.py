
import os
import secrets
from fastapi import FastAPI, Header, HTTPException
from youtubesearchpython import VideosSearch

app = FastAPI(title="SMART MUSIC API")

API_KEY = os.getenv("SMART_API_KEY", "")

@app.get("/")
async def home():
    return {
        "status": "online",
        "name": "SMART MUSIC API"
    }

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/search")
async def search_song(
    query: str,
    x_api_key: str = Header(default="")
):
    if not API_KEY or not secrets.compare_digest(x_api_key, API_KEY):
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    try:
        search = VideosSearch(query, limit=5)
        results = search.result().get("result", [])

        return {
            "status": "success",
            "query": query,
            "results": [
                {
                    "title": v.get("title"),
                    "duration": v.get("duration"),
                    "link": v.get("link"),
                    "thumbnail": v.get("thumbnails", [None])[0]
                }
                for v in results
            ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
