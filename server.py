from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from main import search_jobs

app = FastAPI()

app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")


@app.get("/")
def home():
    return FileResponse("frontend/index.html")


@app.get("/search")
def search(keywords: str, location: str = ""):

    keyword_list = [
        keyword.strip()
        for keyword in keywords.split(",")
        if keyword.strip()
    ]

    results = search_jobs(keyword_list, location)

    return {
        "total": len(results),
        "jobs": results
    }