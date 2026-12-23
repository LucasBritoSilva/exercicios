# Funcionário com bônus
# ---------------------------------------------------------------------------
# Objetivo : criar Funcionario(nome, salario), com pagamento() retornando
#            o salário. Criar Gerente(nome, salario, bonus), herdando de
#            Funcionario. Usar super().__init__ para inicializar os atributos
#            comuns e sobrescrever pagamento() para somar salário e bônus,
#            reutilizando super().pagamento(). Considere valores válidos.
# Entrada  : nenhuma; criar Funcionario("Ana", 2500) e
#            Gerente("Bruno", 4000, 1000).
# Saída    : nome e pagamento de cada funcionário, com duas casas decimais.
# Exemplo  : Saída:
#            Ana: R$ 2500.00
#            Bruno: R$ 5000.00

class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def pagamento(self):
        return self.salario


class Gerente(Funcionario):
    def __init__(self, nome, salario, bonus):
        super().__init__(nome, salario)
        self.bonus = bonus

    def pagamento(self):
        return super().pagamento() + self.bonus


funcionario = Funcionario("Ana", 2500)
gerente = Gerente("Bruno", 4000, 1000)

print(f"{funcionario.nome}: R$ {funcionario.pagamento():.2f}")
print(f"{gerente.nome}: R$ {gerente.pagamento():.2f}")
