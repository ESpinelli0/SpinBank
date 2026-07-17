import sqlite3

from app_folder.models_folder.usuario import Usuario
from app_folder.models_folder.role import Role

from time import sleep

class UsuarioRepository:

    def __init__(self, conexao: sqlite3.Connection):
        self.conexao = conexao
        self.cursor = conexao.cursor()

    def criar_usuario(self, usuario: Usuario):

        if self.buscar_por_username_repo(usuario.username) is None:
            self.cursor.execute("""
                INSERT INTO usuario
                (username, senha_hash, role, ativo)
                VALUES (?, ?, ?, ?)
            """, (
                usuario.username,
                usuario.senha_hash,
                usuario.role.value,
                usuario.ativo
            ))

            self.conexao.commit()

            usuario.id = self.cursor.lastrowid

            return usuario
        elif self.buscar_por_username_repo(usuario.username) is not None:
            print("Usuario já existe !")
            sleep(2)
            return None
    def buscar_por_username_repo(self, username: str) -> Usuario | None:

        self.cursor.execute("""
            SELECT *
            FROM usuario
            WHERE username = ?
        """, (username,))

        resultado = self.cursor.fetchone()

        if resultado is None:
            return None

        usuario = Usuario(
            id=resultado[0],
            username=resultado[1],
            senha_hash=resultado[2],
            role=Role(resultado[3]),
            ativo=bool(resultado[4]),
            data_criacao=resultado[5]
        )

        return usuario

    def consultar_senha_repo(self, usuario: Usuario) -> str:
        return usuario.senha_hash
    
    def deletar_usuario_repo(self, username) -> bool:
        self.cursor.execute("""
        DELETE FROM usuario WHERE username = ?
""", (username,))
        self.conexao.commit()

    def alterar_permissao_repo(self, id_usuario: int, permissao: int):
        sql = """
            UPDATE usuario
            SET role = ?
            WHERE id = ?
        """

        self.cursor.execute(sql, (permissao, id_usuario))
        self.conexao.commit()