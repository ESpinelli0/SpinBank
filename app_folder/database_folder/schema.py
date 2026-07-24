def criar_tabelas(conexao):
    cursor = conexao.cursor() 
    # Usuario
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
    # Resto das tabelas

    # Clientes

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cliente(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_usuario INTEGER NOT NULL,

            nome_completo TEXT NOT NULL,
            cpf TEXT UNIQUE NOT NULL,
            data_nascimento TEXT NOT NULL,
            telefone TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            endereco TEXT NOT NULL,
            data_cadastro TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (id_usuario) REFERENCES usuario(id)
)

""")
    
    # Conta
    sql_conta = """
        CREATE TABLE IF NOT EXISTS conta(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_cliente INTEGER NOT NULL,
        numero_de_conta TEXT UNIQUE NOT NULL,
        agencia TEXT NOT NULL,
        saldo REAL NOT NULL DEFAULT 0,

        FOREIGN KEY (id_cliente) REFERENCES cliente(id)
        
        )

"""
    cursor.execute(sql_conta)
    
    conexao.commit()
