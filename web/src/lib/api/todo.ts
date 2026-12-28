// Client for the todos API (api/app/routers/todos.py).
export type TodoStatus = 'open' | 'completed';

// Mirrors TodoResponse in api/app/schemas/todo.py
export interface Todo {
	id: string;
	title: string;
	description: string | null;
	status: TodoStatus;
	due_date: string | null;
	completed_at: string | null;
	created_at: string;
	updated_at: string;
}

// Mirrors TodoCreate
export interface TodoCreate {
	title: string;
	description?: string | null;
	due_date?: string | null;
}

// Mirrors TodoUpdate
export type TodoUpdate = Partial<Pick<Todo, 'title' | 'description' | 'status' | 'due_date'>>;

import { request } from "#lib/api.ts";

// Endpoint

export const listTodos = () => request<Todo[]>("/todos");

export const createTodo = (data: TodoCreate) =>
  request<Todo>("/todos", { method: "POST", body: JSON.stringify(data) });

export const updateTodo = (id: string, data: TodoUpdate) =>
  request<Todo>(`/todos/${id}`, { method: "PUT", body: JSON.stringify(data) });

export const deleteTodo = (id: string) =>
  request<void>(`/todos/${id}`, { method: "DELETE" });
