def test_listar_rentas_vacio(client):
    response = client.get("/rentals/")
    assert response.status_code == 200
    assert response.json() == []
