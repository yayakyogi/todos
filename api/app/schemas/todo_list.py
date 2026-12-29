from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.todo import TodoResponse


class TodoListCreate(BaseModel):
    """Request body for POST /todo-lists"""

    name: str = Field(..., min_length=1, max_length=255)


class TodoListUpdate(BaseModel):
    """Request body from POST /todo-lists/{list_id}"""

    name: str | None = Field(None, min_length=1, max_length=255)


class TodoListResponse(BaseModel):
    """Basic TodoList response."""

    id: UUID
    name: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

class TodoListDetailResponse(TodoListResponse):
    """TodoList response including its todos."""

    todos: list[TodoResponse] = Field(default_factory=list)
