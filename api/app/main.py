from fastapi import FastAPI

from app.routers import todo_lists, todos

app = FastAPI(title="Todo List")
app.include_router(todos.router)
app.include_router(todo_lists.router)


@app.get("/")
def read_root():
    return {"message": "Hello World!"}
