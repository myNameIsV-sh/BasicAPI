def test_create_user(client):
    """POST: Criar usuário"""
    payload = {"nome": "Neymar", "cpf": "1010", "nascimento": "05/02/1992"}
    res = client.post('/users', json=payload)

    assert res.status_code == 201
    assert res.json['nome'] == "Neymar"

def test_get_users(client):
    """GET: Listar todos"""
    client.post('/users', json={"nome": "Admin", "cpf": "0", "nascimento": "0"})
    res = client.get('/users')

    assert res.status_code == 200
    assert len(res.json) == 1

def test_update_user(client):
    """PUT: Atualizar"""
    client.post('/users', json={"nome": "Antigo", "cpf": "1", "nascimento": "1"})
    res = client.put('/users/1', json={"nome": "Novo", "cpf": "1", "nascimento": "1"})

    assert res.status_code == 200
    assert res.json['nome'] == "Novo"

def test_delete_user(client):
    """DELETE: Remover"""
    client.post('/users', json={"nome": "Sair", "cpf": "0", "nascimento": "0"})
    res = client.delete('/users/1')

    assert res.status_code == 200
    assert "sucesso" in res.json['mensagem']