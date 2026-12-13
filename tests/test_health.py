import pytest
from app.main import create_app
from app.extensions import db


@pytest.fixture
def client():
    app = create_app()
    app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
    })

    with app.app_context():
        db.create_all()

        with app.test_client() as client:
            yield client

        db.session.remove()
        db.drop_all()


def test_health_endpoint(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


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
        json={
            "title": "Updated Task",
            "status": "in_progress"
        }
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

    