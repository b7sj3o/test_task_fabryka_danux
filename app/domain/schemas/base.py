from enum import Enum
from pydantic import BaseModel


class BaseSchema(BaseModel):
    class Config:
        from_attributes = True


class DictionariesEnum(Enum):
    PRINCIPAL = "тіло"
    INTEREST = "відсотки"
    ISSUANCE = "видача"
    COLLECTION = "збір"