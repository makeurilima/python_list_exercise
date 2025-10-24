# Crie uma classe chamada 'ContaBancaria' (Saque) com o atributo 'saldo'.
# Crie  o método 'sacar' que recebe um valor e o subtrai do saldo.
# Crie um objeto com saldo inicial de 200, saque 50 e imprima o saldo final.

class ContaBancariaSaque:
    def __init__(self, saldo_inicial=0):
        self.saldo = saldo_inicial
    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
        else:
            print('Saldo insuficiente')

conta3= ContaBancariaSaque(200)
conta3.sacar(50)
print(f'Saldo final após saque: R$ {conta3.saldo}')