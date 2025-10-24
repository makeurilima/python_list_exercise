# Crie uma classe chamada 'Musica' com os atributos 'nome' e 'artista'.
# Adicione o método 'tocar' que imprime "Tocando [nome] de [artista]".
# Crie um objeto e chame o método 'tocar'.

class Musica:
    def __init__(self, nome, artista):
        self.nome = nome
        self.artista = artista

    def tocar(self):
        print(f'Tocando {musica_aleatoria.nome} de {musica_aleatoria.artista}')

musica_aleatoria = Musica("Vienna", "Billy Joel")
musica_aleatoria.tocar()




