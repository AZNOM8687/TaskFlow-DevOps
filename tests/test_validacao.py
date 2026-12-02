from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_titulo_vazio_retorna_422():
    assert client.post("/tasks", json={"title": ""}).status_code == 422


def test_excluir_tarefa_inexistente_retorna_404():
    assert client.delete("/tasks/99").status_code == 404
