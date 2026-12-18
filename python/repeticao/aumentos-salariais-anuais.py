# Aumentos salariais anuais
# ---------------------------------------------------------------------------
# Objetivo : calcular o salário em 2003 de um funcionário contratado em 1995
#            por R$ 1000.00, com aumento de 1.5% em 1996 e, a partir de 1997, o
#            dobro do percentual do ano anterior.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o salário de 2003 com 2 casas decimais.
# Exemplo  : Saída:
#            Salário em 2003: R$ 13036.15

salario = 1000.0
percentual = 1.5

for ano in range(1996, 2004):
    salario += salario * percentual / 100
    percentual *= 2

print(f"Salário em 2003: R$ {salario:.2f}")
