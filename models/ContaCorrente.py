import Conta
import Transacao

class ContaCorrente(Conta):
    def __init__(self, numero, cliente, limite=500, limite_saques=3):
        super().__init__(numero, cliente)
        self.limite = limite
        self.limite_saques = limite_saques

    def sacar(self, valor):
        numero_saques = len([transacao for transacao in self.historico.transacoes if transacao.tipo == "saque"])
        
        if valor > self.limite:
            print("Valor do saque excede o limite.")
            return False
        
        if numero_saques >= self.limite_saques:
            print("Número máximo de saques diários excedido.")
            return False
        else:
            return super().sacar(valor)
        
    def __str__(self):
        return f"""\
        === Conta Corrente ===
        Agência:\t{self.agencia}
        Número:\t{self.numero}
        Titular:\t{self.cliente.nome}
        Saldo:\tR$ {self.saldo:.2f}
        Limite:\tR$ {self.limite:.2f}
        Limite Saques Diários:\t{self.limite_saques}
        """