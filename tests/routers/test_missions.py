import pytest

@pytest.fixture()
def seeded_missions(client):
    data = [
        {"title": "Missão Escarlate", "reward": 2, "difficulty": 3},
        {"title": "Missão SuperNova", "reward": 5, "difficulty": 2}
    ]
    
    for mission in data:
        response = client.post("/missions/", json=mission)
        assert response.status_code == 201


# POST /missions/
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
        "difficulty": 3,
        "coin": 1
    }


def test_create_mission_with_negative_reward_returns_422(client):
    response = client.post(
        "/missions/",
        json={"title": "Mission Test Error 422", "reward": -1, "difficulty": 3}
    )
    assert response.status_code == 422


def test_create_mission_with_coin_above_2000_returns_422(client):
    response = client.post(
        "missions/",
        json={"title": "Mission Test Error 422", "reward": 4, "difficulty": 2, "coin": 3000}
    )
    assert response.status_code == 422


# GET /missions/
def test_list_missions(client, seeded_missions):
    response = client.get("/missions/")
    assert response.status_code == 200
    assert response.json() == [
        {"title": "Missão Escarlate", "reward": 2, "difficulty": 3, "id": 1, "coin": 1},
        {"title": "Missão SuperNova", "reward": 5, "difficulty": 2, "id": 2, "coin": 1}
    ]


# GET /missions/{mission_id}
def test_get_mission_by_id(client, seeded_missions):
    response = client.get(
        "/missions/1",
    )
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "title": "Missão Escarlate", 
        "reward": 2, 
        "difficulty": 3,
        "coin": 1
    }


def test_get_missing_mission_returns_404(client, seeded_missions):
    response = client.get(
        "/missions/3"
    )
    assert response.status_code == 404


# PUT /missions/{mission_id}
def test_update_mission(client, seeded_missions):
    updated_data = {"title": "Missão SuperMan", "reward": 5, "difficulty": 5, "coin": 2}

    response = client.put("/missions/1", json=updated_data)
    assert response.status_code == 200
    assert response.json() == {"id": 1, **updated_data}

    get_response = client.get("/missions/1")
    assert get_response.json() == {"id": 1, **updated_data}


def test_update_missing_mission_returns_404(client, seeded_missions):
    response = client.put(
        "/missions/3",
        json={
            "title": "Missão Escarlate", 
            "reward": 5, 
            "difficulty": 5
        }
    )
    assert response.status_code == 404


# DELETE /missions/{mission_id}
def test_delete_mission(client, seeded_missions):
    response = client.delete(
        "/missions/1"
    )
    assert response.status_code == 204
    response_get = client.get(
        "/missions/1"
    )
    assert response_get.status_code == 404

