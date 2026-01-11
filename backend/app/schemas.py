from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, EmailStr, Field


# User Schemas
class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    email: EmailStr = Field(..., max_length=100)


class UserCreate(UserBase):
    password: str = Field(..., min_length=6, max_length=40)


class UserRead(UserBase):
    id: int
    is_active: bool
    is_superuser: bool

    class Config:
        from_attributes = True


class UserList(BaseModel):
    items: List[UserRead]
    total: int


class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=3, max_length=20)
    email: Optional[EmailStr] = Field(None, max_length=100)
    password: Optional[str] = Field(None, min_length=6, max_length=40)
    is_active: Optional[bool] = None
    is_superuser: Optional[bool] = None


# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None


# Post Schemas
class PostBase(BaseModel):
    title: str
    content: str
    summary: Optional[str] = None
    is_published: bool = False


class PostCreate(PostBase):
    pass


class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    summary: Optional[str] = None
    is_published: Optional[bool] = None


class BatchAction(BaseModel):
    ids: List[int]


class PostRead(PostBase):
    id: int
    created_at: datetime
    updated_at: datetime
    author_id: int
    author: Optional[UserRead] = None

    class Config:
        from_attributes = True


class PostList(BaseModel):
    items: List[PostRead]
    total: int


# Comment Schemas
class CommentBase(BaseModel):
    content: str


class CommentCreate(CommentBase):
    post_id: int


class CommentRead(CommentBase):
    id: int
    created_at: datetime
    author_id: int
    post_id: int
    author: Optional[UserRead] = None

    class Config:
        from_attributes = True


class CommentList(BaseModel):
    items: List[CommentRead]
    total: int


# Site Settings Schemas
class SiteSettingsBase(BaseModel):
    title: str
    subtitle: str
    footer_text: str


class SiteSettingsRead(SiteSettingsBase):
    id: int

    class Config:
        from_attributes = True


class SiteSettingsUpdate(BaseModel):
    title: Optional[str] = None
    subtitle: Optional[str] = None
    footer_text: Optional[str] = None
