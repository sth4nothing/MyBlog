from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import joinedload
from sqlmodel import Session, select

from ..database import get_session
from ..models import Comment, Post, User
from ..schemas import CommentCreate, CommentList, CommentRead
from .deps import get_current_user

router = APIRouter()


@router.post("/", response_model=CommentRead)
def create_comment(
    comment_in: CommentCreate,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    post = db.get(Post, comment_in.post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    db_comment = Comment(**comment_in.dict(), author_id=current_user.id)
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)

    # Fetch with author for the response
    statement = (
        select(Comment)
        .where(Comment.id == db_comment.id)
        .options(joinedload(Comment.author))
    )
    return db.exec(statement).first()


@router.get("/post/{post_id}", response_model=CommentList)
def read_comments(
    post_id: int, skip: int = 0, limit: int = 50, db: Session = Depends(get_session)
):
    statement = (
        select(Comment)
        .where(Comment.post_id == post_id)
        .options(joinedload(Comment.author))
        .order_by(Comment.created_at.desc())
    )

    # Count total
    count_statement = select(func.count()).select_from(statement.subquery())
    total = db.exec(count_statement).one()

    comments = db.exec(statement.offset(skip).limit(limit)).all()
    return {"items": comments, "total": total}


@router.delete("/{comment_id}")
def delete_comment(
    comment_id: int,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    comment = db.get(Comment, comment_id)
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")

    # Only author or admin can delete
    if comment.author_id != current_user.id and not current_user.is_superuser:
        raise HTTPException(
            status_code=403, detail="Not authorized to delete this comment"
        )

    db.delete(comment)
    db.commit()
    return {"ok": True}
