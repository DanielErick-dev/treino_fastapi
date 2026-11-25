import pytest

@pytest.fixture()
def missoes_prontas(client):
    data = [
        {"title": "Missão Escarlate", "reward": 2, "difficulty": 3},
        {"title": "Missão SuperNova", "reward": 5, "difficulty": 2}
    ]
    
    for mission in data:
        response = client.post("/missions/", json=mission)
        assert response.status_code == 201


def test_response_mission(client):
    response = client.get("/missions/")
    print(response.json())
    assert response.status_code == 200
    


def test_create_mission(client):
    response = client.post(
        "/missions/",
        json={"title": "Missão Escarlate", "reward": 2, "difficulty": 3}
    )
    assert response.status_code == 201
    assert response.json() == {
        "id": 1,
        "title": "Missão Escarlate",
        "reward": 2, 
        "difficulty": 3
    }

def test_response_one_mission(client, missoes_prontas):
    response = client.get(
        "/missions/1",
    )
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "title": "Missão Escarlate", 
        "reward": 2, 
        "difficulty": 3
    }

# def test_delete_mission(client):
#     response = client.delete(
#         "/missions/{1}/"
#     )
#     assert response.status_code == 204