# Percentual de vendedores que bateram a meta
# ---------------------------------------------------------------------------
# Objetivo : descobrir quem vendeu mais que a meta. A função analisar_meta
#            recebe a meta e o dicionário {vendedor: vendas} e retorna a lista
#            de nomes e a fração de vendedores que a bateram.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a lista de vendedores e o percentual com 1 casa decimal.
# Exemplo  : Saída:
#            Bateram a meta: ['João', 'Julia', 'Ana']
#            Percentual: 50.0%


def analisar_meta(meta, vendas):
    vendedores = []

    for nome, valor in vendas.items():
        if valor > meta:
            vendedores.append(nome)

    percentual = len(vendedores) / len(vendas)
    return vendedores, percentual


meta = 10000
vendas = {
    "João": 15000,
    "Julia": 27000,
    "Marcus": 9900,
    "Maria": 3750,
    "Ana": 10300,
    "Alon": 7870,
}

vendedores, percentual = analisar_meta(meta, vendas)

print(f"Bateram a meta: {vendedores}")
print(f"Percentual: {percentual:.1%}")
