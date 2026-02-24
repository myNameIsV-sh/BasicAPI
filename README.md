# API de Gerenciamento de Usuários e Instituições
Esta é uma API simples desenvolvida em Flask para gerenciar usuários e instituições de ensino. O projeto foi criado com o objetivo de validar o fluxo de desenvolvimento de uma API, desde a criação das rotas até a implementação de testes unitários.

## Características do Projeto

- Sem Banco de Dados: Os dados são armazenados temporariamente em listas na memória (users_db e instituicoes_db).
- Sem Validações Complexas: O foco é a estrutura das rotas e a comunicação HTTP.
- CRUD Completo: Implementação de métodos GET, POST, PUT e DELETE para ambas as entidades.
- Testes Automatizados: Estrutura pronta para execução de testes com Pytest.

## Estrutura de Pastas
```
.
├── app.py                   # Ponto de entrada da API e definição de rotas
├── models/                  # Definição das classes (User e InstituicaoEnsino)
│   ├── User.py
│   └── InstituicaoEnsino.py
├── tests/                   # Testes unitários e configurações
│   ├── conftest.py
│   ├── test_app.py
│   └── test_instituicoes.py
├── requirements.txt         # Dependências do sistema (Flask, Pytest)
├── TESTING.txt              # Guia rápido para testes manuais no Insomnia
└── README.md
```
## Como Executar
1. Instale as dependências:
```
pip install -r requirements.txt
```
2. Inicie o servidor:
```
flask run
```
A API estará disponível em http://127.0.0.1:5000.

## Como Testar
**Testes Automatizados (Pytest)**

Para rodar todos os testes de uma vez e validar a integridade do código:
```
pytest
```
**Testes Manuais (Insomnia)**

Para testar os endpoints manualmente, consulte o arquivo TESTING.txt na raiz do projeto. Ele contém todos os endereços e exemplos de JSON para cada funcionalidade.
