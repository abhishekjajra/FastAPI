from fastapi.testclient import TestClient
from webcrawling import app
import pytest

client=TestClient(app)

# test webcrawling api
def test_web():
    response=client.get("/news")
    assert response.status_code == 200