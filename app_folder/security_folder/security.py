import bcrypt


def gerar_hash(senha: str) -> str:
    senha = senha.strip()
    return bcrypt.hashpw(
        senha.encode(),
        bcrypt.gensalt()
    ).decode()


def verificar_senha(senha: str, hash_salvo: str) -> bool:
    return bcrypt.checkpw(
        senha.encode(),
        hash_salvo.encode()
    )