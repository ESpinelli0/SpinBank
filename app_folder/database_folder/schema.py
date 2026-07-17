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
    
    conexao.commit()
