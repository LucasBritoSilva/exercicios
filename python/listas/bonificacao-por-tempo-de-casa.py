# Custo da bonificação por tempo de casa
# ---------------------------------------------------------------------------
# Objetivo : calcular quanto custa pagar R$ 1000 a cada funcionário com mais de
#            20 anos de casa.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a quantidade de funcionários bonificados e o custo total.
# Exemplo  : Saída:
#            Funcionários bonificados: 6
#            Custo total: R$ 6000

anos_casa_funcionarios = [
    10, 15, 20, 25, 30, 47, 2, 5, 5, 6, 18, 32, 10, 1, 1, 2, 3, 3, 2, 1, 10,
    40, 21, 10, 1, 2, 5, 7, 7, 6, 9, 19,
]

bonificados = 0

for anos in anos_casa_funcionarios:
    if anos > 20:
        bonificados += 1

print(f"Funcionários bonificados: {bonificados}")
print(f"Custo total: R$ {bonificados * 1000}")
