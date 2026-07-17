from app_folder.repository_folder.usuario_repository import UsuarioRepository
from app_folder.database_folder.connection import conectar
from app_folder.models_folder.usuario import Usuario
from app_folder.security_folder.security import verificar_senha, gerar_hash
from bcrypt import *
from app_folder.utils_folder.utils import *
from app_folder.models_folder.role import Role

class service_class:
    def __init__(self, repo: UsuarioRepository):
        self.repo = repo
        
    def buscar_por_username(self, username: str):
        return self.repo.buscar_por_username_repo(username)
            
    def criar_usuario_service(self, usuario: Usuario) -> Usuario | None:
        return self.repo.criar_usuario(usuario)
        
    def verificar_senha_service(self, usuario: Usuario, senha_digitada: str) -> bool:
        senha_hash = self.repo.consultar_senha_repo(usuario=usuario)
        aprovado = checkpw(senha_digitada.encode("utf-8"), senha_hash.encode("utf-8"))
        if aprovado:
            print("{Mensagem do Service} Login feito !") 
            return True
        else:
            return False
    def deletar_usuario_service(self, username):
        if self.buscar_por_username(username=username) is not None:
            self.repo.deletar_usuario_repo(username)
        escrever("Usuario Deletado com sucesso !")
        sleep(2)
    
    def setar_cargo_service(self, username: str, cargo_desejado: int):
        usuario = self.buscar_por_username(username=username)
        self.repo.alterar_permissao_repo(usuario.id, cargo_desejado)
        usuario.role = cargo_desejado
        
