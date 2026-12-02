import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.fixture
def tarefas():
    concluida = client.post("/tasks", json={"title": "Estudar Git", "done": True}).json()
    pendente = client.post("/tasks", json={"title": "Revisar CI"}).json()
    return concluida, pendente


def test_sem_filtro_lista_todas(tarefas):
    assert client.get("/tasks").json() == list(tarefas)


def test_filtra_por_status(tarefas):
    concluida, pendente = tarefas
    assert client.get("/tasks", params={"done": "true"}).json() == [concluida]
    assert client.get("/tasks", params={"done": "false"}).json() == [pendente]
