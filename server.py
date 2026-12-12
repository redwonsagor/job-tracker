from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from database import search_database

app = FastAPI()

app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")


@app.get("/")
def home():
    return FileResponse("frontend/index.html")


@app.get("/search")
def search(keywords: str, location: str = ""):

    keyword_list = [
        k.strip() for k in keywords.split(",")
        if k.strip()
    ]

    jobs = search_database(keyword_list, location.strip())

    return {
        "total": len(jobs),
        "jobs": jobs
    }