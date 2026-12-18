# Comparação de carteiras de ações
# ---------------------------------------------------------------------------
# Objetivo : achar a ação que mais subiu e a que mais caiu, em percentual, e
#            comparar R$ 1000 investidos na carteira A e na B, divididos em
#            partes iguais entre as ações de cada uma. Os preços são os do
#            curso.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : as duas ações de destaque, o valor final de cada carteira e a que
#            rendeu mais.
# Exemplo  : Saída:
#            Mais subiu: JBSS3 (19.0%)
#            Mais caiu: VALE3 (-15.2%)
#            Carteira A: R$ 1009.25
#            Carteira B: R$ 997.70
#            A carteira A rendeu mais

acoes = {
    'PETR4': [37.78, 37.01],
    'VALE3': [77.05, 65.3],
    'ITUB4': [33.52, 33.74],
    'ABEV3': [13.71, 11.81],
    'WEGE3': [36.57, 38.35],
    'BBAS3': [27.38, 29.41],
    'JBSS3': [25.17, 29.96],
    'SBSP3': [73.63, 75.07],
}

carteiraA = ['PETR4', 'VALE3', 'JBSS3', 'SBSP3']
carteiraB = ['WEGE3', 'BBAS3', 'ITUB4', 'ABEV3']

variacoes = {}

for acao, precos in acoes.items():
    variacoes[acao] = precos[1] / precos[0] - 1

subiu = max(variacoes, key=variacoes.get)
caiu = min(variacoes, key=variacoes.get)

print(f"Mais subiu: {subiu} ({variacoes[subiu]:.1%})")
print(f"Mais caiu: {caiu} ({variacoes[caiu]:.1%})")

finais = {}

for nome, carteira in [("A", carteiraA), ("B", carteiraB)]:
    valor_por_acao = 1000 / len(carteira)
    finais[nome] = 0

    for acao in carteira:
        finais[nome] += valor_por_acao * (1 + variacoes[acao])

    print(f"Carteira {nome}: R$ {finais[nome]:.2f}")

melhor = max(finais, key=finais.get)

print(f"A carteira {melhor} rendeu mais")
