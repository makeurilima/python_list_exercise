# Crie uma classe chamada 'ContaBancaria' (Depósito) com o atributo 'saldo'.
# Crie o método 'depositar' que recebe um valor e o adiciona ao saldo.
# Crie um objeto, deposite 100 e depois imprima o saldo atualizado.

class ContaBancariaDeposito:
    def __init__(self, saldo_inicial=0):
        self.saldo= saldo_inicial

    def depositar(self, valor):
        self.saldo += valor

conta2= ContaBancariaDeposito()
conta2.depositar(100)

print(f'Saldo após depósito: R$ {conta2.saldo}')