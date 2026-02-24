import sys
import os
import pytest

# Resolve o caminho uma única vez para todos os testes
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app as flask_app
from app import users_db as db


@pytest.fixture
def app():
    yield flask_app


@pytest.fixture
def client(app):
    # Setup
    app.config.update({"TESTING": True})
    db.clear()

    yield app.test_client()

    # Teardown (opcional: limpar após o teste)
    db.clear()