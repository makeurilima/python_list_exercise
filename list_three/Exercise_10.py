# Crie uma classe chamada 'Filme' com os atributos 'titulo' e 'diretor'.
# Crie um objeto para representar um filme de sua escolha.
# Imprima o diretor do filme.

class Filme:
    def __init__(self, titulo, diretor):
        self.titulo = titulo
        self.diretor = diretor

filme_maior_bilheteria = Filme("Avatar", "James Cameron")

print(f' O diretor do filme foi {filme_maior_bilheteria.diretor}')

