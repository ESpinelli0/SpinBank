from datetime import datetime
from app_folder.models_folder.role import Role


class Usuario:

    def __init__(
        self,
        username: str,
        senha_hash: str,
        role: Role,
        data_criacao=None,
        ativo: bool = True,
        id: int | None = None
    ):
        self.id = id
        self.username = username
        self.senha_hash = senha_hash
        self.role = role
        self.ativo = ativo

        if data_criacao is None:
            self.data_criacao = datetime.now()
        else:
            self.data_criacao = data_criacao
      