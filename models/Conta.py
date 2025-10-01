import Historico

class Conta:
    def __init__(self, numero, cliente):
        self._saldo = 0
        self._numero = numero
        self._agencia = "001"
        self._cliente = cliente
        self._historico = Historico()

    @classmethod
    def nova_conta(cls, numero, cliente):
        return cls(numero, cliente)

    @property
    def saldo(self):
        return float(self._saldo or 0)

    @property
    def numero(self):
        return self._numero

    @property
    def agencia(self):
        return self._agencia

    @property
    def cliente(self):
        return self._cliente

    @property
    def historico(self):
        return self._historico
    
    @property.setter
    def saldo(self, valor):
        if valor >= 0:
            self._saldo = valor
        else :
            print("valor inválido para saldo.")
    
    def sacar(self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente para o saque.")
            return False
        else:
            self.saldo -= valor
            return True
        
    def depositar(self, valor):
        if(valor <= 0):
            print("Valor inválido para depósito.")
            return False
        else:
            self.saldo += valor
            return True
    