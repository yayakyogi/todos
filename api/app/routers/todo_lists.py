from datetime import UTC, datetime
from uuid import UUID

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import select

from app.db import DbSession
from app.models import TodoList
from app.schemas.todo_list import TodoListCreate, TodoListResponse, TodoListUpdate

router = APIRouter(prefix="/todo-lists", tags=["todo-lists"])


def get_todo_list_or_404(todo_list_id: UUID, session: DbSession) -> TodoList:
    todolist = session.scalars(
        select(TodoList).where(TodoList.id == todo_list_id)
    ).first()

    if not todolist:
        raise HTTPException(status_code=404, detail="Todo list not found")
    return todolist


@router.get("", response_model=list[TodoListResponse])
def list_todo_lists(
    session: DbSession, skip: int = Query(0, ge=0), limit: int = Query(10, ge=1, le=100)
):
    query = (
        select(TodoList)
        .order_by(TodoList.created_at, TodoList.id)
        .offset(skip)
        .limit(limit)
    )

    return session.scalars(query).all()


@router.post("", response_model=TodoListResponse, status_code=201)
def create_todo_list(todo_list: TodoListCreate, session: DbSession):
    new_todo_list = TodoList(**todo_list.model_dump())
    session.add(new_todo_list)
    session.flush()
    session.refresh(new_todo_list)
    return new_todo_list


@router.get("/{todo_list_id}", response_model=TodoListResponse)
def get_todo_list(todo_list_id: UUID, session: DbSession):
    return get_todo_list_or_404(todo_list_id, session)


@router.put("/{todo_list_id}", response_model=TodoListResponse)
def update_todo_list(todo_list_id: UUID, update: TodoListUpdate, session: DbSession):
    todo_list = get_todo_list_or_404(todo_list_id, session)
    for key, value in update.model_dump(exclude_unset=True).items():
        setattr(todo_list, key, value)

    session.add(todo_list)
    session.flush()
    session.refresh(todo_list)
    return todo_list


@router.delete("/{todo_list_id}", status_code=204)
def delete_todo_list(todo_list_id: UUID, session: DbSession):
    todo_list = get_todo_list_or_404(todo_list_id, session)
    todo_list.deleted_at = datetime.now(UTC)
    session.flush()
