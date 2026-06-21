from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr

# Schemas describe the JSON shapes going in and out of the API.
# They are separate from the ORM models so the database and the API can
# evolve independently (e.g. we never expose password_hash to clients).


# ---------- Users ----------
class UserSignUp(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserSignIn(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    user_id: int
    username: str
    email: EmailStr
    created_at: datetime

    # Let Pydantic read values straight off an ORM object (user.user_id, ...).
    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ---------- Posts ----------
class PostCreate(BaseModel):
    title: str
    content: str


class PostOut(BaseModel):
    post_id: int
    user_id: int
    title: str
    content: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
