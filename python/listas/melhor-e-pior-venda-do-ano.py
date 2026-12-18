# Melhor e pior faturamento do ano
# ---------------------------------------------------------------------------
# Objetivo : encontrar o valor de vendas do melhor e do pior mês do ano a
#            partir das listas dos dois semestres.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : os dois valores.
# Exemplo  : Saída:
#            Melhor mês: 49051
#            Pior mês: 9650

vendas_1sem = [25000, 29000, 22200, 17750, 15870, 19900]
vendas_2sem = [19850, 20120, 17540, 15555, 49051, 9650]

vendas = vendas_1sem + vendas_2sem

print(f"Melhor mês: {max(vendas)}")
print(f"Pior mês: {min(vendas)}")
