def test_create_and_get_todo_list(client):
    create_response = client.post("/todo-lists", json={"name": "Work"})

    assert create_response.status_code == 201
    created = create_response.json()
    assert created["name"] == "Work"
    assert created["created_at"] is not None
    assert created["updated_at"] is not None

    get_response = client.get(f"/todo-lists/{created['id']}")

    assert get_response.status_code == 200
    assert get_response.json()["id"] == created["id"]
    assert get_response.json()["name"] == "Work"


def test_list_todo_lists_with_pagination(client):
    client.post("/todo-lists", json={"name": "Personal"})
    client.post("/todo-lists", json={"name": "Shopping"})

    response = client.get("/todo-lists", params={"skip": 1, "limit": 1})

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_create_todo_list_requires_name(client):
    response = client.post("/todo-lists", json={})

    assert response.status_code == 422
