# Crie uma classe chamada 'Livro' com os atributos 'titulo' e 'paginas'.
# Crie um objeto para representar o livro "Dom Casmurro" com 256 páginas.
# Imprima o título do livro.

class Livro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas

livro_classico = Livro("Dom Casmurro", 256)
print(f'O título do livro é: {livro_classico.titulo}')

