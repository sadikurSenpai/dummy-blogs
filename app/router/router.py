from fastapi import APIRouter

from app.router import auth, blog_posts

# A single router that bundles every feature router together.
api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(blog_posts.router)
