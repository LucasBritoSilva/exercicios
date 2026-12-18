# Melhor e pior mês com participação no faturamento
# ---------------------------------------------------------------------------
# Objetivo : relacionar as listas de meses e de vendas para nomear o melhor e o
#            pior mês, calcular o faturamento do ano e quanto o melhor mês
#            representa dele.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o melhor mês, o pior mês, o faturamento total e a participação do
#            melhor.
# Exemplo  : Saída:
#            O melhor mês do ano foi nov com 49051 vendas
#            O pior mês do ano foi dez com 9650 vendas
#            Faturamento total: 261486
#            Participação do melhor mês: 18.8%

meses = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
vendas_1sem = [25000, 29000, 22200, 17750, 15870, 19900]
vendas_2sem = [19850, 20120, 17540, 15555, 49051, 9650]

vendas = vendas_1sem + vendas_2sem
melhor = max(vendas)
pior = min(vendas)
total = sum(vendas)

print(f"O melhor mês do ano foi {meses[vendas.index(melhor)]} com {melhor} vendas")
print(f"O pior mês do ano foi {meses[vendas.index(pior)]} com {pior} vendas")
print(f"Faturamento total: {total}")
print(f"Participação do melhor mês: {melhor / total:.1%}")
