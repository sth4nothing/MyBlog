from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlmodel import Session, select

from ..core import security
from ..database import get_session
from ..models import User
from ..schemas import UserCreate, UserList, UserRead, UserUpdate
from .deps import get_current_active_superuser, get_current_user

router = APIRouter()


@router.get("/", response_model=UserList)
def read_users(
    skip: int = 0,
    limit: int = 100,
    q: str = None,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_active_superuser),
):
    statement = select(User)
    if q:
        statement = statement.where(
            (User.username.contains(q)) | (User.email.contains(q))
        )

    # Count total
    count_statement = select(func.count()).select_from(statement.subquery())
    total = db.exec(count_statement).one()

    users = db.exec(statement.offset(skip).limit(limit)).all()
    return {"items": users, "total": total}


@router.post("/", response_model=UserRead)
def create_user(
    user_in: UserCreate,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_active_superuser),
):
    user = db.exec(select(User).where(User.username == user_in.username)).first()
    if user:
        raise HTTPException(status_code=400, detail="Username already registered")

    db_user = User(
        username=user_in.username,
        email=user_in.email,
        hashed_password=security.get_password_hash(user_in.password),
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@router.patch("/{user_id}", response_model=UserRead)
def update_user(
    user_id: int,
    user_in: UserUpdate,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    # Check permissions: Admin can edit anyone, regular user can only edit themselves
    if not current_user.is_superuser and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not enough permissions")

    db_user = db.get(User, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    update_data = user_in.dict(exclude_unset=True)

    # Only admin can change roles or active status
    if not current_user.is_superuser:
        update_data.pop("is_superuser", None)
        update_data.pop("is_active", None)
    else:
        # Prevent demoting or deactivating the last superuser
        is_demoting = (
            "is_superuser" in update_data and update_data["is_superuser"] is False
        )
        is_deactivating = (
            "is_active" in update_data and update_data["is_active"] is False
        )

        if (is_demoting or is_deactivating) and db_user.is_superuser:
            # Count how many active superusers are left
            active_superusers = db.exec(
                select(User)
                .where(User.is_superuser == True)
                .where(User.is_active == True)
            ).all()

            if len(active_superusers) <= 1 and active_superusers[0].id == db_user.id:
                raise HTTPException(
                    status_code=400,
                    detail="Cannot demote or deactivate the last active administrator",
                )

    if "password" in update_data:
        password = update_data.pop("password")
        db_user.hashed_password = security.get_password_hash(password)

    for key, value in update_data.items():
        setattr(db_user, key, value)

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_active_superuser),
):
    db_user = db.get(User, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    if db_user.id == current_user.id:
        raise HTTPException(status_code=400, detail="Cannot delete yourself")

    db.delete(db_user)
    db.commit()
    return {"ok": True}
