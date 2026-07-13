from models_folder.role import Role
from datatime import datatime

class Usuario:
    id: int
    username: str
    senha_hash: str
    role: Role
    ativo: bool
    data_criacao: str


    def calcularData(data: str = None):
        if data == None:
            return datatime.now()


    def __init__(self,  id: int | None = None, username: str, senha_hash: str, role: Role, ativo: bool = True, data_criacao: str = calcularData()):
        self.username = username
        # Senha ainda sem tratamento 
        self.senha_hash = senha_hash
        self.role = role
        self.ativo = ativo
        self.data_criacao = self.data_criacao
      