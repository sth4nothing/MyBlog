from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from ..database import get_session
from ..models import SiteSettings, User
from ..schemas import SiteSettingsRead, SiteSettingsUpdate
from .deps import get_current_active_superuser

router = APIRouter()


@router.get("/", response_model=SiteSettingsRead)
def get_settings(db: Session = Depends(get_session)):
    settings = db.exec(select(SiteSettings)).first()
    if not settings:
        # Initialize default settings if not exists
        settings = SiteSettings()
        db.add(settings)
        db.commit()
        db.refresh(settings)
    return settings


@router.patch("/", response_model=SiteSettingsRead)
def update_settings(
    settings_in: SiteSettingsUpdate,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_active_superuser),
):
    settings = db.exec(select(SiteSettings)).first()
    if not settings:
        settings = SiteSettings()
        db.add(settings)

    settings_data = settings_in.dict(exclude_unset=True)
    for key, value in settings_data.items():
        setattr(settings, key, value)

    db.add(settings)
    db.commit()
    db.refresh(settings)
    return settings
