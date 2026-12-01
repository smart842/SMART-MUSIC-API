
from fastapi import FastAPI
from youtubesearchpython import VideosSearch

app = FastAPI(title="SMART MUSIC API")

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
async def search_song(query: str):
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
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
      
