# Faixas de salário por comissão calculando o índice
# ---------------------------------------------------------------------------
# Objetivo : desafio da contagem de vendedores por faixa de salário (R$ 200.00
#            mais 9% das vendas): chegar à posição da lista de contadores
#            direto pelo salário, sem vários ifs.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a quantidade de vendedores em cada faixa.
# Exemplo  : Saída:
#            $200 - $299: 1
#            $300 - $399: 1
#            $400 - $499: 1
#            $500 - $599: 2
#            $600 - $699: 3
#            $700 - $799: 1
#            $800 - $899: 0
#            $900 - $999: 0
#            $1000 em diante: 0

vendas = [1000, 2000, 3000, 4000, 5000, 6000, 5500, 4500, 3600]

contadores = [0] * 9

for venda in vendas:
    salario = 200 + venda * 0.09
    posicao = min(int(salario // 100) - 2, 8)
    contadores[posicao] += 1

for posicao in range(8):
    print(f"${200 + posicao * 100} - ${299 + posicao * 100}: {contadores[posicao]}")

print(f"$1000 em diante: {contadores[8]}")
