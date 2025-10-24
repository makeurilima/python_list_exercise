# Crie uma classe chamada 'Pessoa' com os atributos 'nome' e 'idade'.
# Use o método construtor '__init__' para que, ao criar um objeto, você já possa fornecer o nome e a idade.
# Crie um objeto da classe 'Pessoa' com o nome "Alice" e 'idade 30'.
# Imprima o atributo 'nome' do objeto.

class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

pessoa_definida = Pessoa("Alice", 30)
print(f'Nome: {pessoa_definida.nome}')
