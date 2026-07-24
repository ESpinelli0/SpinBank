from app_folder.database_folder.connection import conectar

conexao = conectar()
cursor = conexao.cursor()
cursor.execute("DELETE FROM usuario")
cursor.execute("DELETE FROM sqlite_sequence WHERE name='usuario'")
conexao.commit()