# Crie uma classe chamada 'Carro' que receba marca e modelo em seu Construtor.
# Crie o método 'mostrar_info' que imprime "Marca: [marca], Modelo: [modelo]".
# Crie um objeto da classe Carro e chame o método 'mostrar_info'.


class Carro:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def mostrar_info(self):
        print(f'A marca do carro é: {self.marca}')
        print(f'O modelo do carro é: {self.modelo}')

carro_opçao = Carro("Hyundai", "HB20")
carro_opçao.mostrar_info()


