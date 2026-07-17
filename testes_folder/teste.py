from bcrypt import *
from app_folder.security_folder.security import verificar_senha, gerar_hash

def main():
    senha: str = input("Digite sua senha: ").encode()
    print(senha)
    senha_hash = gerar_hash(senha.decode())
    print(senha_hash)
    senha2:str = input("Digite a senha novamente !").encode()
    senha_hash2 = gerar_hash(senha2.decode())
    print(senha_hash2)
    if senha_hash == senha_hash2:
        print("Login aprovado !")
    else:
        print("login inválido !")


if __name__ == "__main__":
    main()