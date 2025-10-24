# Crie uma classe chamada 'ContaBancaria' (Saldo inicial) com o atributo 'saldo', inicializando-o com o valor de 0.
# Crie um objeto dessa classe e imprima o saldo inicial.

class ContaBancaria:
    def __init__(self):
        self.saldo = 0
conta1= ContaBancaria()
print(f'Saldo inicial: R$ {conta1.saldo}')



