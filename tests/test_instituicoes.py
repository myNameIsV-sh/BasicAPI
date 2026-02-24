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

def test_get_instituicoes(client):
    """Teste de listagem (GET)"""
    # Cria uma instituição para garantir que a lista não está vazia
    client.post('/instituicoes', json={"codigo": "1", "nome": "Escola A"})

    response = client.get('/instituicoes')
    assert response.status_code == 200
    assert len(response.json) >= 1

def test_get_instituicao_by_codigo(client):
    """Teste de busca por código (GET)"""
    client.post('/instituicoes', json={"codigo": "2500", "nome": "Escola Busca"})

    response = client.get('/instituicoes/2500')
    assert response.status_code == 200
    assert response.json['nome'] == "Escola Busca"

def test_update_instituicao(client):
    """Teste de atualização (PUT)"""
    client.post('/instituicoes', json={"codigo": "555", "nome": "Antigo"})

    payload = {
        "nome": "Novo Nome",
        "co_uf": "25",
        "co_municipio": "2502003",
        "qt_mat_bas": 100,
        "qt_mat_prof": 0,
        "qt_mat_eja": 0,
        "qt_mat_esp": 5
    }
    response = client.put('/instituicoes/555', json=payload)

    assert response.status_code == 200
    assert response.json['nome'] == "Novo Nome"

def test_delete_instituicao(client):
    """Teste de remoção (DELETE)"""
    client.post('/instituicoes', json={"codigo": "999", "nome": "Eliminar"})

    response = client.delete('/instituicoes/999')
    assert response.status_code == 200
    assert "removida com sucesso" in response.json['mensagem']