from fastapi import APIRouter
from app.routers.pages import posts  # TEMP import — goes away once posts live in the DB

router = APIRouter(prefix="/api/posts", tags=["posts"])

@router.get("/")
def get_posts():
    return posts