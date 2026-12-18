# Principais custos pela regra 80/20
# ---------------------------------------------------------------------------
# Objetivo : calcular a participação de cada custo no total, montar o ranking
#            decrescente e marcar as linhas que juntas chegam a 80% dos gastos,
#            incluindo a que completa esse valor.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o ranking com os percentuais e as linhas que representam 80%.
# Exemplo  : Saída (resumo):
#            Ranking de custos:
#            Custo Mercadorias Vendidas: 58.9%
#            Logística: 17.0%
#            Despesas Comerciais: 10.1%
#            Despesas administrativas: 7.6%
#            Juros e Resultado Financeiro: 5.8%
#            Impostos: 0.3%
#            Outros Itens: 0.2%
#            Participações em outros Empreendimentos: 0.1%
#            Linhas que representam 80% do total: Custo Mercadorias Vendida ...

custos = [
    (10131.7, 'Custo Mercadorias Vendidas'), (2916, 'Logística'),
    (1741, 'Despesas Comerciais'), (1305, 'Despesas administrativas'),
    (28, 'Outros Itens'), (997, 'Juros e Resultado Financeiro'),
    (14, 'Participações em outros Empreendimentos'), (58, 'Impostos'),
]

total = 0

for valor, nome in custos:
    total += valor

acumulado = 0
principais = []

print("Ranking de custos:")

for valor, nome in sorted(custos, reverse=True):
    print(f"{nome}: {valor / total:.1%}")

    if acumulado < total * 0.8:
        principais.append(nome)
        acumulado += valor

print(f"Linhas que representam 80% do total: {', '.join(principais)}")
