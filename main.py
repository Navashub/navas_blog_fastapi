from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

posts: list[dict] = [
    {
        "id": 1,
        "author": "Navas Herbert",
        "title": "Getting Started with FastAPI",
        "content": "FastAPI makes building APIs in Python fast, intuitive, and fun.",
        "date_posted": "August 16, 2026",
    },
    {
        "id": 2,
        "author": "John Doe",
        "title": "Why Python Dominates Web Development",
        "content": "From Django to FastAPI, Python offers powerful tools for building modern web apps.",
        "date_posted": "August 16, 2026",
    },
]

@app.get("/", include_in_schema=False)
@app.get("/posts", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"posts": posts, "title": "Home"})

@app.get("/api/posts")
def get_posts():
    return posts