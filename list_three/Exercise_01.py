# Crie uma classe chamada 'Produto' com os atributos 'nome' e 'preço'.
# Crie um objeto dessa classe.
# Atribua um nome e um preço a esse objeto e depois imprima seus valores.

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

meu_produto = Produto("Cadeira Gamer", 745.00)
print(f'Nome do produto: {meu_produto.nome}')
print(f'Preço do produto: R$ {meu_produto.preco: }')

