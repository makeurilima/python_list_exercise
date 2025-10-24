# Crie uma classe chamada 'Funcionario' com os atributos 'nome' e 'salario'.
# Crie um método 'aumentar_salario' que recebe um percentual de aumento e atualiza o salário.
# Crie um objeto com salário 1000, aplique um aumento de 10% e imprima o novo salário.

class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario
    def aumentar_salario(self, percentual):
        aumento = self.salario * percentual / 100
        self.salario += aumento
func1= Funcionario("João", 1000)
func1.aumentar_salario(10)
print(f'O novo salário do funcionário é R$ {func1.salario}!')
