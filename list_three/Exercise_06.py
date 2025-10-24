# Crie uma classe chamada 'Triangulo' com os atributos 'base' e 'altura'.
# Adicione o método 'calcular_area' que retorna o resultado de (base * altura) / 2.
# Crie um objeto, chame o método e imprima o resultado.

class Triangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return (self.base * self.altura) / 2

triangulo_base = float(input('Digite aqui a medida de base: '))
triangulo_altura = float(input('Digite aqui a medida de altura: '))
resultado = Triangulo(triangulo_base, triangulo_altura)

resultado.calcular_area()
print(f'A área do triângulo é {resultado.calcular_area()}')

