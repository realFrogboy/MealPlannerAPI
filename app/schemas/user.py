"""Pydantic schemas for user registration, login, and token responses."""

from datetime import datetime

from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    """Payload for registering a new user."""

    email: EmailStr
    password: str


class UserOut(BaseModel):
    """Public user data returned by the API."""

    id: int
    email: EmailStr
    created_at: datetime

    model_config = {"from_attributes": True}


class Token(BaseModel):
    """JWT token response."""

    access_token: str
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    """Payload for user login."""

    email: EmailStr
    password: str
