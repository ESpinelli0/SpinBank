from datetime import datetime

class Cliente:


    def __init__(self,
        id_usuario: str,
        nome_completo: str,
        cpf: str,
        telefone: str,
        email: str,
        endereco: str,
        data_nascimento: str = None,
        data_criacao: str | None = None,
        id: int | None = None):
        self.id_usuario = id_usuario
        self.nome_completo = nome_completo
        self.cpf = cpf
        self.data_nascimento = data_nascimento
        self.telefone = telefone
        self.email = email
        self.endereco = endereco
        self.id = id
        if data_criacao is None:
            self.data_criaddcao = datetime.now()
        else:
            self.data_criacao = data_criacao
        
