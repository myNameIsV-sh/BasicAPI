from flask import Flask, jsonify, request

from models.User import User

app = Flask(__name__)

# Banco de dados temporário
users_db = []

@app.get('/users')
def get_users():
    return jsonify([u.to_dict() for u in users_db])

@app.get('/users/<int:user_id>')
def get_user(user_id):
    usuario_encontrado = None
    for user in users_db:
        if user.id == user_id:
            usuario_encontrado = user
            break

    if usuario_encontrado is None:
        return jsonify({"erro": "Usuário não encontrado"}), 404

    return jsonify(usuario_encontrado.to_dict()), 200

@app.post('/users')
def create_user():
    data = request.get_json()
    novo_id = len(users_db) + 1

    novo_usuario = User(
        id=novo_id,
        nome=data.get('nome'),
        cpf=data.get('cpf'),
        nascimento=data.get('nascimento')
    )

    users_db.append(novo_usuario)
    return jsonify(novo_usuario.to_dict()), 201

@app.put('/users/<int:user_id>')
def update_user(user_id):
    data = request.get_json()
    usuario_encontrado = None

    for user in users_db:
        if user.id == user_id:
            usuario_encontrado = user
            break

    if usuario_encontrado is None:
        return jsonify({"erro": "Usuário não encontrado"}), 404

    usuario_encontrado.nome = data.get('nome')
    usuario_encontrado.cpf = data.get('cpf')
    usuario_encontrado.nascimento = data.get('nascimento')

    return jsonify(usuario_encontrado.to_dict()), 200

@app.delete('/users/<int:user_id>')
def delete_user(user_id):
    usuario_para_remover = None
    for user in users_db:
        if user.id == user_id:
            usuario_para_remover = user
            break

    if usuario_para_remover is None:
        return jsonify({"erro": "Usuário não encontrado"}), 404

    users_db.remove(usuario_para_remover)
    return jsonify({"mensagem": f"Usuário {user_id} removido com sucesso"}), 200

if __name__ == '__main__':
    app.run(debug=True)