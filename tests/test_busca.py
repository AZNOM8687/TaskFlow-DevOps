from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_busca_tarefa_existente():
    tarefa = client.post("/tasks", json={"title": "Estudar Git"}).json()

    resposta = client.get(f"/tasks/{tarefa['id']}")

    assert resposta.status_code == 200
    assert resposta.json() == tarefa


def test_busca_tarefa_inexistente():
    assert client.get("/tasks/99").status_code == 404
