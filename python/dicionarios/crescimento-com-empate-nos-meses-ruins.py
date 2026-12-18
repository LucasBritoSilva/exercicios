# Crescimento com empate nos meses ruins
# ---------------------------------------------------------------------------
# Objetivo : calcular qual seria o crescimento do semestre de 2023 frente a
#            2022 se os meses que venderam menos em 2023 tivessem ao menos
#            empatado com 2022.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o crescimento simulado com 1 casa decimal.
# Exemplo  : Saída:
#            Crescimento simulado: 7.7%

vendas_22 = {"jan": 15000, "fev": 15500, "mar": 14000, "abr": 16600, "mai": 16300, "jun": 17000}
vendas_23 = {"jan": 17000, "fev": 15000, "mar": 17500, "abr": 16900, "mai": 16000, "jun": 18500}

total_simulado = 0

for mes in vendas_22:
    total_simulado += max(vendas_22[mes], vendas_23[mes])

crescimento = total_simulado / sum(vendas_22.values()) - 1

print(f"Crescimento simulado: {crescimento:.1%}")
