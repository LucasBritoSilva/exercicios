# Vendedores que bateram a meta
# ---------------------------------------------------------------------------
# Objetivo : percorrer com um laço for a lista de vendedores e valores e
#            mostrar quem bateu a meta de 10000.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o nome e o valor vendido por quem atingiu a meta.
# Exemplo  : Saída:
#            João vendeu 15000
#            Julia vendeu 27000
#            Ana vendeu 10300

meta = 10000
vendas = [
    ["João", 15000],
    ["Julia", 27000],
    ["Marcus", 9900],
    ["Maria", 3750],
    ["Ana", 10300],
    ["Alon", 7870],
]

for vendedor in vendas:
    if vendedor[1] >= meta:
        print(f"{vendedor[0]} vendeu {vendedor[1]}")
