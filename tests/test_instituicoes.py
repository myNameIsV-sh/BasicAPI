def test_create_instituicao(client):
    """Teste de criação (POST)"""
    payload = {
        "codigo": "25000160",
        "nome": "ESCOLA TESTE",
        "co_uf": "25",
        "co_municipio": "2502003",
        "qt_mat_bas": 100,
        "qt_mat_prof": 0,
        "qt_mat_eja": 0,
        "qt_mat_esp": 5
    }
    response = client.post('/instituicoes', json=payload)
    assert response.status_code == 201
    assert response.json['codigo'] == "25000160"