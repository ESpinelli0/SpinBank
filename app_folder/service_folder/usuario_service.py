from app_folder.repository_folder.usuario_repository import UsuarioRepository
from app_folder.database_folder.connection import conectar
from app_folder.models_folder.usuario import Usuario
from app_folder.security_folder.security import verificar_senha, gerar_hash
from bcrypt import *
from app_folder.utils_folder.utils import *
from app_folder.models_folder.role import Role
from app_folder.models_folder.cliente import Cliente
from app_folder.models_folder.conta import Conta

from datetime import datetime
from random import Random


class service_class:
    def __init__(self, repo: UsuarioRepository):
        self.repo = repo
        
    def buscar_por_username(self, username: str):
        return self.repo.buscar_por_username_repo(username)
            
    def criar_usuario_cliente_service(self,cliente: Cliente ,usuario: Usuario) -> Usuario | None:
        #Caso cliente exista
        if cliente is not None:

            cliente.id_usuario = usuario.id                               
        # Caso cliente não exista
        return self.repo.criar_usuario_cliente_repo(usuario)
        
    def cadastrar_usuario_service(self, cliente_list: list):
        cliente = Cliente(id_usuario=cliente_list[0],nome_completo= cliente_list[1], cpf= cliente_list[2], telefone=cliente_list[3],email= cliente_list[4], endereco=cliente_list[5], data_nascimento= cliente_list[6], data_criacao= datetime.now())
        return self.repo.cadastrar_cliente_repo(cliente=cliente)

    def verificar_senha_service(self, usuario: Usuario, senha_digitada: str) -> bool:
        senha_hash = self.repo.consultar_senha_repo(usuario=usuario)
        aprovado = checkpw(senha_digitada.encode(), senha_hash.encode())
        if aprovado:
            print("[SISTEMA] Login feito !") 
            carregando()
            return True
        elif aprovado is not True:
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

    def desativar_usuario(self, username: str):
        usuario = self.buscar_por_username(username=username)
        self.repo.desativar_usuario_repo(usuario)
        
    def ativar_usuario(self, username: str):
        usuario = self.buscar_por_username(username=username)
        self.repo.ativar_usuario_repo(usuario)





    # Cliente

    def verificar_existencia_cliente(self, usuario: Usuario) -> bool:
        return self.repo.verificar_existencia_cliente_repo()

    def cadastrar_cliente(self, cliente):

      return self.repo.cadastrar_cliente_repo(cliente)

    # Conta

    def mostrar_saldo_service(self,numero_da_conta: str):
        return self.repo.consultar_saldo_repo(numero_de_conta=numero_da_conta)

    def gerar_numero(self):
        random = Random()
        numero = str(random.randrange(1000000, 9999999))
        while self.repo.consultar_numero_de_conta_conta_repo(numero):
            numero = str(random.randrange(1000000, 9999999))
        return numero

    def mostrar_numero_conta(self, usuario_id: int):
        return self.repo.consultar_numero_de_conta_repo(usuario_id=usuario_id)
    
    def cadastrar_conta(self, cliente: Cliente):
     
        conta = Conta(cliente)

        while self.repo.consultar_numero_de_conta_conta_repo(
            conta.numero_de_conta
        ):
            conta.numero_de_conta = self.gerar_numero()

        return self.repo.insert_conta_repo(conta)

    # Funções praticas
