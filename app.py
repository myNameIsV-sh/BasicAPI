from flask import Flask, jsonify, request

from models.User import User
from models.InstituicaoEnsino import InstituicaoEnsino

app = Flask(__name__)

# Banco de dados temporário
# Banco de dados temporário populado com 10 usuários
users_db = [
    User(1, "Ana Souza", "111.222.333-44", "15/05/1985"),
    User(2, "Bruno Carvalho", "222.333.444-55", "20/03/1992"),
    User(3, "Carla Peixoto", "333.444.555-66", "10/12/1978"),
    User(4, "Diego Oliveira", "444.555.666-77", "05/07/1995"),
    User(5, "Elena Martins", "555.666.777-88", "22/01/1988"),
    User(6, "Fabio Santos", "666.777.888-99", "30/08/1990"),
    User(7, "Gisele Ramos", "777.888.999-00", "12/11/1982"),
    User(8, "Henrique Lima", "888.999.000-11", "18/04/2001"),
    User(9, "Isabela Costa", "999.000.111-22", "25/09/1997"),
    User(10, "João Ferreira", "000.111.222-33", "03/06/1980")
]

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

instituicoes_db = [
    InstituicaoEnsino("25000160", "ESCOLA MEIF PROFESSOR RAIMUNDO SEVERINO ANDRADE", "25", "2502003", 177, 0, 0, 8),
    InstituicaoEnsino("25000210", "COLEGIO ESTADUAL DA PRATA", "25", "2507507", 850, 120, 45, 15),
    InstituicaoEnsino("25000345", "ESCOLA MUNICIPAL DONA LOURDES", "25", "2504009", 320, 0, 0, 10),
    InstituicaoEnsino("25000480", "CENTRO DE ENSINO TECNICO DA PARAIBA", "25", "2507507", 0, 500, 200, 5),
    InstituicaoEnsino("25000590", "ESCOLA EMEF SANTA ROSA", "25", "2501005", 145, 0, 30, 4),
    InstituicaoEnsino("25000620", "INSTITUTO EDUCACIONAL PASSO A PASSO", "25", "2502003", 210, 0, 0, 12),
    InstituicaoEnsino("25000730", "ESCOLA ESTADUAL DOUTOR JOSE LINS", "25", "2503001", 600, 80, 110, 20),
    InstituicaoEnsino("25000855", "EMEF PROFESSORA MARIA DO CARMO", "25", "2507507", 430, 0, 0, 18),
    InstituicaoEnsino("25000910", "COLEGIO MILITAR TIRADENTES", "25", "2502003", 950, 0, 0, 25),
    InstituicaoEnsino("25001020", "ESCOLA RURAL MONTE ALEGRE", "25", "2501005", 45, 0, 15, 2)
]

@app.get('/instituicoes')
def get_instituicoes():
    return jsonify([i.to_dict() for i in instituicoes_db])

@app.get('/instituicoes/<string:codigo>')
def get_instituicao(codigo):
    instituicao_encontrada = None
    for inst in instituicoes_db:
        if inst.codigo == codigo:
            instituicao_encontrada = inst
            break

    if instituicao_encontrada is None:
        return jsonify({"erro": "Instituição não encontrada"}), 404

    return jsonify(instituicao_encontrada.to_dict()), 200


@app.post('/instituicoes')
def create_instituicao():
    data = request.get_json()

    nova_inst = InstituicaoEnsino(
        codigo=data.get('codigo'),
        nome=data.get('nome'),
        co_uf=data.get('co_uf'),
        co_municipio=data.get('co_municipio'),
        qt_mat_bas=data.get('qt_mat_bas'),
        qt_mat_prof=data.get('qt_mat_prof'),
        qt_mat_eja=data.get('qt_mat_eja'),
        qt_mat_esp=data.get('qt_mat_esp')
    )

    instituicoes_db.append(nova_inst)
    return jsonify(nova_inst.to_dict()), 201

@app.put('/instituicoes/<string:codigo>')
def update_instituicao(codigo):
    data = request.get_json()
    instituicao_encontrada = None

    for inst in instituicoes_db:
        if inst.codigo == codigo:
            instituicao_encontrada = inst
            break

    if instituicao_encontrada is None:
        return jsonify({"erro": "Instituição não encontrada"}), 404

    # Sobrescreve os valores
    instituicao_encontrada.nome = data.get('nome')
    instituicao_encontrada.co_uf = data.get('co_uf')
    instituicao_encontrada.co_municipio = data.get('co_municipio')
    instituicao_encontrada.qt_mat_bas = data.get('qt_mat_bas')
    instituicao_encontrada.qt_mat_prof = data.get('qt_mat_prof')
    instituicao_encontrada.qt_mat_eja = data.get('qt_mat_eja')
    instituicao_encontrada.qt_mat_esp = data.get('qt_mat_esp')

    return jsonify(instituicao_encontrada.to_dict()), 200

@app.delete('/instituicoes/<string:codigo>')
def delete_instituicao(codigo):
    instituicao_para_remover = None
    for inst in instituicoes_db:
        if inst.codigo == codigo:
            instituicao_para_remover = inst
            break

    if instituicao_para_remover is None:
        return jsonify({"erro": "Instituição não encontrada"}), 404

    instituicoes_db.remove(instituicao_para_remover)
    return jsonify({"mensagem": f"Instituição {codigo} removida com sucesso"}), 200


if __name__ == '__main__':
    app.run(debug=True)