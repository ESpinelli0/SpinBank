from app_folder.menus_folder.menu_principal import *
from app_folder.utils_folder.utils import *

def main():
    # Primeira pergunta
    escolha = -1
    while escolha != 0:
        
        menu_princiapal()
        try:
            escolha: int = int(input("Digite sua escolha: "))
        except ValueError:
            print("Digite uma opção valida !")
            sleep(1)

    escrever("Saindo...")

if __name__ == "__main__":
    main()