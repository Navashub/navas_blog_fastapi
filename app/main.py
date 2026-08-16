from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routers import pages, api_posts

app = FastAPI(title="Navas Blog FastAPI")

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(pages.router)
app.include_router(api_posts.router)