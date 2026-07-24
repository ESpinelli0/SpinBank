import sqlite3

from app_folder.models_folder.usuario import Usuario
from app_folder.models_folder.role import Role
from app_folder.models_folder.cliente import Cliente
from app_folder.models_folder.conta import Conta

from time import sleep
from random import random
from datetime import datetime

class UsuarioRepository:

    def __init__(self, conexao: sqlite3.Connection):
        self.conexao = conexao
        self.cursor = conexao.cursor()

    def criar_usuario_cliente_repo(self, usuario: Usuario):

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
            print("Usuario Cadastrado!")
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
    
    def desativar_usuario_repo(self, usuario: Usuario):
       
       sql = """
                UPDATE usuario
                SET ativo = 0
                WHERE id = ?
"""
       self.cursor.execute(sql, (usuario.id,))
       self.conexao.commit()
        

    # Apenas para teste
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

    # Clientes

    def consultar_cliente_repo(self, usuario:Usuario):
        sql = """
            SELECT * FROM cliente
            WHERE id_usuario = ?
"""
        self.cursor.execute(sql, (usuario.id,))
        cliente = self.cursor.fetchall()
        if not cliente:
            return None
        return cliente


    def consultar_id_cliente_repo(self, usuario:Usuario):
        sql = """
            SELECT id FROM cliente
            WHERE id_usuario = ?
"""
        self.cursor.execute(sql, (usuario.id,))
        cliente_id = self.cursor.fetchone()
        if cliente_id is not None:
            cliente_id = cliente_id[0]
        return cliente_id

    def cadastrar_cliente_repo(self, cliente: Cliente):

        self.cursor.execute(
            """
            INSERT INTO cliente
            (id_usuario, nome_completo, cpf, data_nascimento, telefone, email, endereco)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                cliente.id_usuario,
                cliente.nome_completo,
                cliente.cpf,
                cliente.data_nascimento,
                cliente.telefone,
                cliente.email,
                cliente.endereco
            )
        )

        self.conexao.commit()

        cliente.id = self.cursor.lastrowid

        return cliente

    def gerar_obj_cliente_repo(self, usuario_id, nome_completo, cpf, telefone, email, endereco, data_nascimento, data_criacao):
        cliente = Cliente(usuario_id, nome_completo, cpf, telefone, email, endereco, data_nascimento,data_criacao= datetime.now())
        return cliente
    # Conta

    def insert_conta_repo(self, conta: Conta):

        sql = """
        INSERT INTO conta(
            id_cliente,
            numero_de_conta,
            agencia,
            saldo
        )
        VALUES (?, ?, ?, ?)
        """

        self.cursor.execute(
            sql,
            (
                conta.cliente.id,
                conta.numero_de_conta,
                conta.agencia,
                conta.saldo
            )
        )

        self.conexao.commit()

        return conta
    def consultar_numero_de_conta_repo(self, usuario_id: int):

        sql = """
        SELECT conta.numero_de_conta
        FROM usuario
        INNER JOIN cliente
            ON cliente.id_usuario = usuario.id
        INNER JOIN conta
            ON conta.id_cliente = cliente.id
        WHERE usuario.id = ?
        """

        self.cursor.execute(
            sql,
            (usuario_id,)
        )

        resultado = self.cursor.fetchone()

        if resultado:
            return resultado[0]

        return None
    def gerar_obj_conta_repo(self, cliente: Cliente):

        sql = """
            SELECT 
                numero_de_conta,
                agencia,
                saldo
            FROM conta
            WHERE id_cliente = ?
        """

        self.cursor.execute(
            sql,
            (cliente.id,)
        )

        resultado = self.cursor.fetchone()


        if resultado is None:
            return None


        conta = Conta(cliente)

        conta.numero_de_conta = resultado[0]
        conta.agencia = resultado[1]
        conta.saldo = resultado[2]


        return conta

    def consultar_saldo_repo(self, numero_de_conta):

        sql = """
            SELECT saldo FROM conta
            WHERE numero_de_conta = ?

    """
        self.cursor.execute(sql, (numero_de_conta,))

        saldo =  self.cursor.fetchone()

        print(f"O seu saldo é de R$ {saldo[0]:.2f}")

        sleep(2.0)

    
    def consultar_numero_de_conta_conta_repo(self, numero_de_conta: str) -> bool:

        sql = """
            SELECT id 
            FROM conta
            WHERE numero_de_conta = ?
        """

        self.cursor.execute(
            sql,
            (numero_de_conta,)
        )

        resultado = self.cursor.fetchone()

        return resultado is not None
    
        #Funções gerais

    def verificar_existencia_cliente_repo(self, usuario: Usuario):
        sql = """
        SELECT id
        from cliente
        WHERE id_usuario = ?
"""
        self.cursor.execute(sql, (usuario.id,))
        
        cliente = self.cursor.fetchone()
        return cliente is not None