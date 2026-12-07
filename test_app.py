from app import app

def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    dados = response.get_json()
    assert dados["status"] == "ok"
    # Falha proposital para validar a barreira de CI (espera 0000 em vez de 7011)
    assert dados["aluno_id"] == "aluno-0000"

def test_upsert_item_sem_nome_retorna_400():
    client = app.test_client()
    response = client.put(
        "/itens/1",
        json={"device_id": "sensor-7011"},
        headers={"X-Aluno-ID": "aluno-7011"}
    )
    assert response.status_code == 400
    assert "erro" in response.get_json()
