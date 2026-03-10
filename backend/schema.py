from typing import Annotated
from pydantic import BaseModel, BeforeValidator, Field, field_serializer


class Task(BaseModel):
    title: str
    description: str | None = None
    completed: bool = False


class TaskPublic(Task):
    id: Annotated[str, BeforeValidator(str)] = Field(alias="_id")
    
    # @field_serializer('id', mode='plain')
    # def capitalize(self, value: ObjectId) -> str:
    #     return str(value)
    