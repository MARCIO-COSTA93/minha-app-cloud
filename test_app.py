from app import app

def test_health_endpoint():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"
    assert data["aluno_id"] == "aluno-0000"

def test_put_item_invalido():
    client = app.test_client()
    resp = client.put("/itens/1", json={})
    assert resp.status_code == 400
