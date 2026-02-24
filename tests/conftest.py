import sys
import os
import pytest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app as flask_app
from app import users_db, instituicoes_db

@pytest.fixture
def app():
    yield flask_app

@pytest.fixture
def client(app):
    app.config.update({"TESTING": True})

    # Limpa as listas antes de cada teste para garantir isolamento
    users_db.clear()
    instituicoes_db.clear()

    yield app.test_client()

    users_db.clear()
    instituicoes_db.clear()