# Crie uma classe chamada 'Retangulo' com os atributos 'largura' e 'altura'.
# Adicione o método 'calcular_area' que retorna o resultado de largura * altura.
# Crie um objeto, chame o método e imprima o valor retornado.

class Retangulo:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura

    def calcular_area(self):
        return self.largura * self.altura

retangulo_largura = float(input('Digite aqui a medida de largura do retangulo: '))
retangulo_altura = float(input('Digite aqui a medida de altura do retangulo: '))
resultado = Retangulo(retangulo_largura, retangulo_altura)

print(f'O valor da área do retângulo é {resultado.calcular_area()}')



