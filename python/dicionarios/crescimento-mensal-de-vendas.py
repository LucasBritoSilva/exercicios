# Crescimento das vendas do semestre
# ---------------------------------------------------------------------------
# Objetivo : calcular o crescimento de cada mês do 1º semestre de 2023 em
#            relação a 2022 e o crescimento do semestre.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o percentual de cada mês e o total, com 1 casa decimal.
# Exemplo  : Saída:
#            jan: 13.3%
#            fev: -3.2%
#            mar: 25.0%
#            abr: 1.8%
#            mai: -1.8%
#            jun: 8.8%
#            Total: 6.9%

vendas_22 = {"jan": 15000, "fev": 15500, "mar": 14000, "abr": 16600, "mai": 16300, "jun": 17000}
vendas_23 = {"jan": 17000, "fev": 15000, "mar": 17500, "abr": 16900, "mai": 16000, "jun": 18500}

for mes in vendas_22:
    crescimento = vendas_23[mes] / vendas_22[mes] - 1
    print(f"{mes}: {crescimento:.1%}")

total = sum(vendas_23.values()) / sum(vendas_22.values()) - 1

print(f"Total: {total:.1%}")
