# Três maiores vendas do ano
# ---------------------------------------------------------------------------
# Objetivo : criar a lista com os 3 maiores valores de vendas, retirando cada
#            máximo com o método remove de uma cópia da lista.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a lista com os três maiores valores, em ordem decrescente.
# Exemplo  : Saída:
#            [49051, 29000, 25000]

vendas_1sem = [25000, 29000, 22200, 17750, 15870, 19900]
vendas_2sem = [19850, 20120, 17540, 15555, 49051, 9650]

restantes = vendas_1sem + vendas_2sem
top3 = []

for posicao in range(3):
    maior = max(restantes)
    top3.append(maior)
    restantes.remove(maior)

print(top3)
