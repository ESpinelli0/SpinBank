import sqlite3
from sqlite3 import Connection

class UsuarioRepository:

    def __init__(self, conexao: Connection):
        self.conexao = conexao
        self.cursor = self.conexao.cursor()

