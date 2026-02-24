def test_create_user(client):
    """POST: Criar usuário"""
    payload = {"nome": "Neymar", "cpf": "1010", "nascimento": "05/02/1992"}
    res = client.post('/users', json=payload)

    assert res.status_code == 201
    assert res.json['nome'] == "Neymar"