import io
import urllib.parse
import zipfile
from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy import func
from sqlalchemy.orm import joinedload
from sqlmodel import Session, select

from ..database import get_session
from ..models import Post, User
from ..schemas import BatchAction, PostCreate, PostList, PostRead, PostUpdate
from .deps import get_current_user, get_current_user_optional

router = APIRouter()


@router.post("/", response_model=PostRead)
def create_post(
    post_in: PostCreate,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    db_post = Post(**post_in.model_dump(), author_id=current_user.id)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post


@router.get("/", response_model=PostList)
def read_posts(
    skip: int = 0,
    limit: int = 10,
    q: Optional[str] = None,
    manage: bool = False,
    author_id: Optional[int] = None,
    is_published: Optional[bool] = None,
    sort_by: str = "created_at",
    order: str = "desc",
    db: Session = Depends(get_session),
    current_user: Optional[User] = Depends(get_current_user_optional),
):
    statement = select(Post).options(joinedload(Post.author))

    if manage:
        if not current_user:
            raise HTTPException(status_code=401, detail="Not authenticated")
        if not current_user.is_superuser:
            statement = statement.where(Post.author_id == current_user.id)
        else:
            # Admin can filter by author_id
            if author_id:
                statement = statement.where(Post.author_id == author_id)

        # Filter by status if provided
        if is_published is not None:
            statement = statement.where(Post.is_published == is_published)
    else:
        if current_user:
            # Show all published posts OR drafts by the current user
            statement = statement.where(
                (Post.is_published == True) | (Post.author_id == current_user.id)
            )
        else:
            # Show only published posts for anonymous users
            statement = statement.where(Post.is_published == True)

    if q:
        statement = statement.where(Post.title.contains(q))

    # Sorting
    sort_attr = getattr(Post, sort_by, Post.created_at)
    if order == "asc":
        statement = statement.order_by(sort_attr.asc())
    else:
        statement = statement.order_by(sort_attr.desc())

    # Count total
    count_statement = select(func.count()).select_from(statement.subquery())
    total = db.exec(count_statement).one()

    # Apply pagination
    posts = db.exec(statement.offset(skip).limit(limit)).all()
    return {"items": posts, "total": total}


@router.get("/export")
def export_posts(
    ids: str,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    post_ids = [int(id_str) for id_str in ids.split(",") if id_str.strip()]
    posts = db.exec(select(Post).where(Post.id.in_(post_ids))).all()

    for post in posts:
        if post.author_id != current_user.id and not current_user.is_superuser:
            raise HTTPException(
                status_code=403, detail=f"No permission to export post {post.id}"
            )

    if not posts:
        raise HTTPException(status_code=404, detail="No posts found")

    if len(posts) == 1:
        post = posts[0]
        content = f"# {post.title}\n\n{post.content}"
        filename = urllib.parse.quote(f"{post.title}.md")
        return StreamingResponse(
            io.BytesIO(content.encode()),
            media_type="text/markdown",
            headers={"Content-Disposition": f"attachment; filename*=UTF-8''{filename}"},
        )

    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "a", zipfile.ZIP_DEFLATED, False) as zip_file:
        for post in posts:
            content = f"# {post.title}\n\n{post.content}"
            zip_file.writestr(f"{post.title}.md", content)

    zip_buffer.seek(0)
    return StreamingResponse(
        zip_buffer,
        media_type="application/x-zip-compressed",
        headers={"Content-Disposition": "attachment; filename=posts_export.zip"},
    )


@router.post("/batch-delete")
def batch_delete(
    action: BatchAction,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    for post_id in action.ids:
        db_post = db.get(Post, post_id)
        if db_post:
            if db_post.author_id == current_user.id or current_user.is_superuser:
                db.delete(db_post)
    db.commit()
    return {"ok": True}


@router.post("/batch-publish")
def batch_publish(
    action: BatchAction,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    for post_id in action.ids:
        db_post = db.get(Post, post_id)
        if db_post:
            if db_post.author_id == current_user.id or current_user.is_superuser:
                db_post.is_published = True
                db.add(db_post)
    db.commit()
    return {"ok": True}


@router.post("/batch-unpublish")
def batch_unpublish(
    action: BatchAction,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    for post_id in action.ids:
        db_post = db.get(Post, post_id)
        if db_post:
            if db_post.author_id == current_user.id or current_user.is_superuser:
                db_post.is_published = False
                db.add(db_post)
    db.commit()
    return {"ok": True}


@router.get("/{post_id}", response_model=PostRead)
def read_post(
    post_id: int,
    db: Session = Depends(get_session),
    current_user: Optional[User] = Depends(get_current_user_optional),
):
    statement = select(Post).where(Post.id == post_id).options(joinedload(Post.author))
    post = db.exec(statement).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    if not post.is_published:
        if not current_user or (
            post.author_id != current_user.id and not current_user.is_superuser
        ):
            raise HTTPException(
                status_code=403, detail="Not enough permissions to view this draft"
            )

    return post


@router.patch("/{post_id}", response_model=PostRead)
def update_post(
    post_id: int,
    post_in: PostUpdate,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    db_post = db.get(Post, post_id)
    if not db_post:
        raise HTTPException(status_code=404, detail="Post not found")
    if db_post.author_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")

    post_data = post_in.dict(exclude_unset=True)
    for key, value in post_data.items():
        setattr(db_post, key, value)

    db_post.updated_at = datetime.utcnow()
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post


@router.delete("/{post_id}")
def delete_post(
    post_id: int,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    db_post = db.get(Post, post_id)
    if not db_post:
        raise HTTPException(status_code=404, detail="Post not found")
    if db_post.author_id != current_user.id and not current_user.is_superuser:
        raise HTTPException(status_code=403, detail="Not enough permissions")

    db.delete(db_post)
    db.commit()
    return {"ok": True}
