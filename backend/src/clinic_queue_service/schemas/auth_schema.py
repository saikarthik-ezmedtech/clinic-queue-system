from pydantic import BaseModel, Field


class SignupSchema(BaseModel):
    """Request body for creating a new clinic staff account."""

    email: str = Field(..., examples=["doctor@example.com"])
    password: str = Field(..., min_length=8, examples=["strong-password"])
    role: str = Field(..., examples=["doctor"])


class LoginSchema(BaseModel):
    """Request body for logging in with email and password."""

    email: str = Field(..., examples=["doctor@example.com"])
    password: str = Field(..., examples=["strong-password"])


class TokenResponseSchema(BaseModel):
    """Response returned after successful signup or login."""

    access_token: str
    token_type: str = "bearer"

