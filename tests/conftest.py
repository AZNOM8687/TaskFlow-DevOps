import pytest

from app.main import reset_db


@pytest.fixture(autouse=True)
def limpa_banco():
    reset_db()
    yield
    reset_db()
