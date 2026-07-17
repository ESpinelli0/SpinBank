from app_folder.menus_folder.menu_principal import *
from app_folder.menus_folder.menu_login import mostrar_menu_login
from app_folder.utils_folder.utils import *
from app_folder.database_folder.connection import conectar
from app_folder.service_folder.usuario_service import service_class
from app_folder.models_folder.usuario import Usuario
from app_folder.repository_folder.usuario_repository import UsuarioRepository
from app_folder.models_folder.role import Role
from datetime import datetime
from app_folder.security_folder.security import verificar_senha, gerar_hash
from app_folder.menus_folder.menu_cliente import show_menu_cliente
from app_folder.menus_folder.menu_admin import show_menu_admin


def login(service: service_class) -> Usuario:
    while True:        
        print(mostrar_menu_login())
        username: str = input("Digite seu username: ")
        usuario = service.buscar_por_username(username)

        if usuario is None:
            print("Usuário não encontrado !")
            sleep(1.5)
            continue

        senha_digitada = input("Senha: ")
        

        if service.verificar_senha_service(usuario, senha_digitada = senha_digitada):
            return usuario
        else:
            print("Senha incorreta !")
            sleep(1.5)

def criar_usuario(usuario: Usuario, service: service_class):
    return_service = service.criar_usuario_service(usuario=usuario)
    if return_service == Usuario:
        escrever("Usuario Criado com sucesso !")
        sleep(1.5)

def _main():
    conexao = conectar()
    repo = UsuarioRepository(conexao)
    service = service_class(repo)
    service.setar_cargo_service("EnzoSpinelli", Role.ADMIN.value)

def main():
    conexao = conectar()
    repo = UsuarioRepository(conexao=conexao)
    service = service_class(repo=repo)
    escolha = -1
    while escolha != 0:
        
        menu_princiapal()
        try:
            escolha: int = int(input("Digite sua escolha: "))
        except ValueError:
            print("Digite uma opção valida !")
            sleep(1)
        if escolha == 1:
            usuario = login(service=service)
            match(usuario.role.value):
                case 1:
                    #cliente
                    show_menu_cliente()
                    escolha_cliente:int = int(input("Digite a opção desejada: "))
                    match escolha_cliente:
                        case 1:
                            #consultar_saldo
                            pass
                        case 2:
                            #consultar_extrato
                            pass
                        case 3:
                            # Realizar pix
                            pass
                        case 4:
                            # Transferencia TED/DOC
                            pass                       
                        case 5:
                            #depositar
                            pass
                        case 6 :
                            #sacar
                            pass
                        case 7: 
                            #pagar boletos
                            pass
                        case 8:
                            # Alterar senha
                            pass
                        case 9:
                            # Atualizar dados cadastrais
                            pass
                        case 0:
                            continue
                case 2:
                    # Funcionario
                    pass
                case 3:
                    # Gerente
                    pass
                case 4:
                    # Admin
                    show_menu_admin()
                    escolha_admin = input(f"Olá, ADMIN {usuario.username}, escolha sua opção: ")
            pass
        if escolha == 2:
            username: str = input("Digite o username: ") 
            conferir_ususario = service.buscar_por_username(username=username)
            if conferir_ususario is not None:
                print("[ERRO] - USUARIO JÁ EXISTENTE")
                sleep(2.0)
            elif conferir_ususario == None:
                senha = input("Digite a senha do Usuario: ")
                senha = gerar_hash(senha=senha)
                usuario_temporario = Usuario(username=username, senha_hash=senha, role=Role.CLIENTE, data_criacao= datetime.now(),ativo= 1)
                criar_usuario(usuario_temporario, service)
            pass
        if escolha == 3:
            # recuperar_senha()
            pass

    escrever("Saindo...")

if __name__ == "__main__":
    main()                