class User:
    _id: int
    nome: str
    cpf: str
    nascimento: str

    def __init__(self, id: int, nome: str, cpf: str, nascimento: str):
        # --- Atribuição Real (Onde o dado é salvo no objeto) ---
        self.id = id
        self.nome = nome
        self.cpf = cpf
        self.nascimento = nascimento

    def __repr__(self) -> str:
        return f'<User {self.id}: {self.nome}, {self.cpf}, {self.nascimento}>'

    def to_json(self):
        return {"id": self.id, "nome": self.nome, "cpf": self.cpf, "nascimento": self.nascimento}