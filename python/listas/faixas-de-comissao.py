# Faixas de salário por comissão
# ---------------------------------------------------------------------------
# Objetivo : cada vendedor recebe R$ 200.00 mais 9% das vendas da semana.
#            Usando uma lista de contadores, contar quantos vendedores caem em
#            cada faixa de salário, de 200-299 até 1000 ou mais. Primeira
#            forma, com if e elif.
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

    if salario < 300:
        contadores[0] += 1
    elif salario < 400:
        contadores[1] += 1
    elif salario < 500:
        contadores[2] += 1
    elif salario < 600:
        contadores[3] += 1
    elif salario < 700:
        contadores[4] += 1
    elif salario < 800:
        contadores[5] += 1
    elif salario < 900:
        contadores[6] += 1
    elif salario < 1000:
        contadores[7] += 1
    else:
        contadores[8] += 1

for posicao in range(8):
    print(f"${200 + posicao * 100} - ${299 + posicao * 100}: {contadores[posicao]}")

print(f"$1000 em diante: {contadores[8]}")
