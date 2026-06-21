from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.models import Post, User
from app.schemas.schemas import PostCreate, PostOut

router = APIRouter(prefix="/blogs", tags=["blogs"])


@router.post("", response_model=PostOut, status_code=status.HTTP_201_CREATED)
def create_blog(
    payload: PostCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),  # requires a valid token
):
    post = Post(
        user_id=current_user.user_id,
        title=payload.title,
        content=payload.content,
    )
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


@router.get("", response_model=list[PostOut])
def list_blogs(db: Session = Depends(get_db)):
    # Newest posts first. Anyone can read; no token needed.
    return db.scalars(select(Post).order_by(Post.created_at.desc())).all()
