# Menor número de distribuidores para bater a meta
# ---------------------------------------------------------------------------
# Objetivo : descobrir quantos distribuidores, começando pelos que mais
#            entregam, seriam suficientes para alcançar a meta de 50000
#            veículos no ano.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a quantidade mínima de distribuidores e o total que eles entregam.
# Exemplo  : Saída:
#            15 distribuidores bastariam, entregando 50400 veículos

entregas_distribuidores = [
    5000, 4000, 3900, 3900, 3800, 3200, 3000, 3000, 3000, 3000, 2950, 2950,
    2900, 2900, 2900, 2900, 2900, 2900, 2900, 2900, 2900, 2900, 2900, 2900,
    2900, 2900, 2900, 2900, 2900, 2900, 2900, 2900,
]

meta = 50000
total = 0
quantidade = 0

for entregas in sorted(entregas_distribuidores, reverse=True):
    if total < meta:
        total += entregas
        quantidade += 1

if total >= meta:
    print(f"{quantidade} distribuidores bastariam, entregando {total} veículos")
else:
    print("A meta não seria alcançada")
