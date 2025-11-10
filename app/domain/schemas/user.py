from datetime import datetime

from .base import BaseSchema


class UserSchema(BaseSchema):
    id: int
    login: str
    registration_date: datetime

