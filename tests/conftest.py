import os

os.environ["BROKER"] = "memory"
os.environ["GENERATE_SCHEMAS"] = "false"

import pytest
from fastapi.testclient import TestClient


def pytest_configure():
    os.environ["BROKER"] = "memory"
    os.environ["GENERATE_SCHEMAS"] = "false"


@pytest.fixture
def client():
    from app.main import app

    with TestClient(app) as test_client:
        yield test_client
