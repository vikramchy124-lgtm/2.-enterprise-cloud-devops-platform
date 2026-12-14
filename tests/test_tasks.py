def test_create_task(client):
    response = client.post(
        "/api/tasks",
        json={
            "title": "Learn Kubernetes",
            "description": "Practice Kubernetes and Helm"
        }
    )

    assert response.status_code == 201
    assert response.json["task"]["title"] == "Learn Kubernetes"


def test_get_tasks(client):
    client.post("/api/tasks", json={"title": "Test Task"})

    response = client.get("/api/tasks")

    assert response.status_code == 200
    assert response.json["count"] == 1


def test_update_task(client):
    create_response = client.post(
        "/api/tasks",
        json={"title": "Original Task"}
    )

    task_id = create_response.json["task"]["id"]

    response = client.put(
        f"/api/tasks/{task_id}",
        json={"title": "Updated Task", "status": "in_progress"}
    )

    assert response.status_code == 200
    assert response.json["task"]["title"] == "Updated Task"
    assert response.json["task"]["status"] == "in_progress"


def test_delete_task(client):
    create_response = client.post(
        "/api/tasks",
        json={"title": "Task to Delete"}
    )

    task_id = create_response.json["task"]["id"]

    response = client.delete(f"/api/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json["message"] == "Task deleted successfully"

    get_response = client.get("/api/tasks")
    assert get_response.json["count"] == 0


def test_create_task_without_title(client):
    response = client.post("/api/tasks", json={})

    assert response.status_code == 400
    assert response.json["error"] == "Task title is required"


def test_create_task_with_empty_title(client):
    response = client.post("/api/tasks", json={"title": ""})

    assert response.status_code == 400


def test_update_task_with_invalid_status(client):
    create_response = client.post(
        "/api/tasks",
        json={"title": "Test Task"}
    )

    task_id = create_response.json["task"]["id"]

    response = client.put(
        f"/api/tasks/{task_id}",
        json={"status": "invalid_status"}
    )

    assert response.status_code == 400
    assert response.json["error"] == "Invalid task status"


def test_update_nonexistent_task(client):
    response = client.put(
        "/api/tasks/999",
        json={"title": "Updated Task"}
    )

    assert response.status_code == 404
    assert response.json["error"] == "Task not found"


def test_delete_nonexistent_task(client):
    response = client.delete("/api/tasks/999")

    assert response.status_code == 404
    assert response.json["error"] == "Task not found"
