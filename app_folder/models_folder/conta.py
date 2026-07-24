from random import Random
from app_folder.models_folder.cliente import Cliente


class Conta:

    def __init__(self, cliente: Cliente):

        self.cliente = cliente

        random = Random()

        self.numero_de_conta = str(
            random.randrange(1000000, 9999999)
        )

        self.agencia = str(
            random.randrange(1000, 9999)
        )

        self.saldo = 0.0