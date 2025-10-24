# Crie uma classe chamada 'Cachorro' com o atributo 'nome'.
# Adicione um método chamado 'latir' que imprime a string "Au au!".
# Crie um objeto da classe 'Cachorro' e chame o método 'latir'.

class Cachorro:
    def __init__(self, nome):
        self.nome = nome

    def latir(self):
        print("Au au!")

cachorro_exemplo = Cachorro("PitBull")

print(f'O cachorro é um {cachorro_exemplo.nome}')
cachorro_exemplo.latir()


