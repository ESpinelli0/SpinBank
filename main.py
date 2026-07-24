from datetime import datetime

from app_folder.database_folder.connection import conectar
from app_folder.database_folder.schema import criar_tabelas

from app_folder.repository_folder.usuario_repository import UsuarioRepository
from app_folder.service_folder.usuario_service import service_class

from app_folder.models_folder.usuario import Usuario
from app_folder.models_folder.cliente import Cliente
from app_folder.models_folder.conta import Conta
from app_folder.models_folder.role import Role

from app_folder.security_folder.security import gerar_hash

from app_folder.menus_folder.menu_principal import menu_principal
from app_folder.menus_folder.menu_login import mostrar_menu_login
from app_folder.menus_folder.menu_cliente import show_menu_cliente
from app_folder.menus_folder.menu_admin import show_menu_admin

from app_folder.utils_folder.utils import *

from time import sleep



# =========================================================
# LOGIN
# =========================================================

def login(service: service_class) -> Usuario:

    while True:

        print(mostrar_menu_login())

        username = input(
            "Digite o seu username: "
        ).strip()


        if username == "0":
            return None


        usuario = service.buscar_por_username(username)


        if usuario is None:
            escrever("Usuário inexistente!")
            sleep(2)
            continue


        if usuario.ativo == 0:
            escrever(
                "Conta desativada! Consulte o gerente."
            )
            sleep(2)
            return None



        senha_digitada = input(
            "Senha: "
        ).strip()



        if service.verificar_senha_service(
            usuario,
            senha_digitada
        ):
            return usuario


        print("Senha incorreta!")
        sleep(1.5)



# =========================================================
# CRIAÇÃO DO USUÁRIO
# =========================================================

def criar_usuario(
    usuario: Usuario,
    service: service_class
):

    usuario_criado = service.criar_usuario_cliente_service(
        usuario=usuario,
        cliente=None
    )


    return usuario_criado



# =========================================================
# INFORMAÇÕES DO CLIENTE
# =========================================================

def coletar_dados_cliente(
    usuario: Usuario
):

    print(
        "================ CADASTRO PESSOAL ================="
    )


    nome = " ".join(
        input(
            "Digite o nome completo: "
        )
        .strip()
        .split()
    )


    cpf = (
        input("Digite seu CPF: ")
        .replace(".", "")
        .replace("-", "")
        .strip()
    )


    data_nascimento = input(
        "Digite sua data de nascimento: "
    ).strip()



    telefone = (
        input("Digite seu telefone: ")
        .replace(" ", "")
        .replace("(", "")
        .replace(")", "")
        .replace("-", "")
        .strip()
    )



    email = input(
        "Digite seu e-mail: "
    ).strip().lower()



    endereco = " ".join(
        input(
            "Digite seu endereço: "
        )
        .strip()
        .split()
    )



    cliente = Cliente(
        id_usuario=usuario.id,
        nome_completo=nome,
        cpf=cpf,
        telefone=telefone,
        email=email,
        endereco=endereco,
        data_nascimento=data_nascimento
    )


    return cliente




# =========================================================
# MENU PRINCIPAL
# =========================================================

def main():


    conexao = conectar()

    criar_tabelas(
        conexao
    )


    repo = UsuarioRepository(
        conexao
    )


    service = service_class(
        repo
    )



    escolha = -1



    while escolha != 0:


        menu_principal()


        try:

            escolha = int(
                input(
                    "Digite sua escolha: "
                )
            )


        except ValueError:

            print(
                "Digite uma opção válida!"
            )

            continue



        # =================================================
        # LOGIN
        # =================================================

        if escolha == 1:


            usuario = login(
                service
            )


            if usuario is None:
                continue



            match usuario.role.value:


                case 1:

                    show_menu_cliente()


                    opcao = int(
                        input(
                            "Digite a opção desejada: "
                        )
                    )


                    numero_conta = (
                        service.mostrar_numero_conta(
                            usuario.id
                        )
                    )


                    if opcao == 1:

                        service.mostrar_saldo_service(
                            numero_conta
                        )
                        continue



                case 4:

                    show_menu_admin()


                    opcao_admin = input(
                        f"Olá ADMIN {usuario.username}: "
                    )




        # =================================================
        # CADASTRO
        # =================================================

        elif escolha == 2:



            username = input(
                "Digite o username: "
            ).strip()



            existe = service.buscar_por_username(
                username
            )


            if existe:

                print(
                    "[ERRO] Usuário já existe!"
                )

                sleep(2)

                continue



            senha = input(
                "Digite a senha: "
            ).strip()



            senha_hash = gerar_hash(
                senha
            )



            usuario_temp = Usuario(
                username=username,
                senha_hash=senha_hash,
                role=Role.CLIENTE,
                data_criacao=datetime.now()
            )



            usuario = criar_usuario(
                usuario_temp,
                service
            )



            if usuario is None:

                print(
                    "Erro ao criar usuário!"
                )

                continue



            cliente = coletar_dados_cliente(
                usuario
            )



            cliente = service.cadastrar_cliente(
                cliente
            )



            conta = service.cadastrar_conta(
                cliente
            )


            print(
                "\nUsuário criado com sucesso!"
            )


            print(
                f"Número da conta: {conta.numero_de_conta}"
            )


            print(
                f"Agência: {conta.agencia}"
            )




        elif escolha == 3:

            print(
                "Recuperação de senha em desenvolvimento."
            )



    escrever(
        "Saindo..."
    )



if __name__ == "__main__":

    main()