from app_folder.database_folder.connection import conectar

def resetar_database():
    print("Iniciando reset...")
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("DELETE FROM usuario")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='usuario'")

    cursor.execute("DELETE FROM cliente")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='cliente'")

    cursor.execute("DELETE FROM conta")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='conta'")


    conexao.commit()
    conexao.close()

    print("Banco resetado com sucesso!")