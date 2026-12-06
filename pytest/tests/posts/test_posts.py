from api import endpoints

def test_posts(client):
    response = client.post(endpoints.POST, {})
    assert response.status_code == 201
    assert response.json().get("id") is not None