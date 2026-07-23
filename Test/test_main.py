from fastapi.testclient import TestClient
from main import app
import pytest

client=TestClient(app)
# test home api
def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message":"Hello haramkhoro"}

# test age api 
def test_age():
    response=client.get("/age?age=js")
    assert response.status_code == 422

# test age api with diff parameter at onces
@pytest.mark.parametrize("input,status,json",    # for multiple parameter check 
    [("23",200,{"age":23}),
    ("17",200,{"message":"under age"}),
    ("js",422,None)])

def test_Age(input,status,json):
    response = client.get(f"/age?age={input}")
    assert response.status_code == status
    if status == 200:
        assert response.json() == json


    