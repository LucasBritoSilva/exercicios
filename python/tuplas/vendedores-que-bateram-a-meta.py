# Vendedores que bateram a meta com tuplas
# ---------------------------------------------------------------------------
# Objetivo : percorrer uma lista de tuplas (vendedor, valor), fazendo o
#            unpacking no for, e mostrar quem bateu a meta de 10000.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o nome e o valor vendido por quem atingiu a meta.
# Exemplo  : Saída:
#            João vendeu 15000
#            Julia vendeu 27000
#            Ana vendeu 10300

meta = 10000
vendas = [
    ("João", 15000),
    ("Julia", 27000),
    ("Marcus", 9900),
    ("Maria", 3750),
    ("Ana", 10300),
    ("Alon", 7870),
]

for vendedor, valor in vendas:
    if valor >= meta:
        print(f"{vendedor} vendeu {valor}")
