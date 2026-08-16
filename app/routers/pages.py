from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter(include_in_schema=False)
templates = Jinja2Templates(directory="templates")

# TEMP: same in-memory data as before — moves to Postgres in the next milestone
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

@router.get("/")
@router.get("/posts")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"posts": posts, "title": "Home"})