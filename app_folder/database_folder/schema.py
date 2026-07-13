from database_folder.connection import conectar
from models_folder.usuario import Usuario
import sqlite3

def criar_table_usuarios(conexao):
    cursor = conexao.cursor()
    cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuario(
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        username TEXT NOT NULL UNIQUE,
                        senha_hash TEXT NOT NULL,
                        role INTEGER NOT NULL DEFAULT 1,
                        ativo INTEGER NOT NULL DEFAULT 1,
                        data_criacao TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                        );
""")
    conexao.commit()