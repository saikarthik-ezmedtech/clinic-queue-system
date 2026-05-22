from pydantic import BaseModel, ConfigDict


class CurrentUserResponseSchema(BaseModel):
    """Public user fields returned from protected user endpoints."""

    id: int
    email: str
    role: str

    model_config = ConfigDict(from_attributes=True)

