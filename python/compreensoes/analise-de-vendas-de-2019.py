# Análise das vendas de 2019 com list comprehension
# ---------------------------------------------------------------------------
# Objetivo : criar com list comprehension a lista de vendas de 2019, achar o
#            maior valor e o produto que mais vendeu naquele ano.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a lista, o maior valor e o produto.
# Exemplo  : Saída (resumo):
#            [558147, 712350, 573823, 405252, 718654, 531580, 973139, 89229 ...
#            Maior venda de 2019: 973139
#            Produto que mais vendeu em 2019: geladeira

vendas_produtos = [
    ('iphone', 558147, 951642), ('galaxy', 712350, 244295),
    ('ipad', 573823, 26964), ('tv', 405252, 787604),
    ('máquina de café', 718654, 867660), ('kindle', 531580, 78830),
    ('geladeira', 973139, 710331), ('adega', 892292, 646016),
    ('notebook dell', 422760, 694913), ('notebook hp', 154753, 539704),
    ('notebook asus', 887061, 324831), ('microsoft surface', 438508, 667179),
    ('webcam', 237467, 295633), ('caixa de som', 489705, 725316),
    ('microfone', 328311, 644622), ('câmera canon', 591120, 994303),
]

vendas_2019 = [vendas2019 for produto, vendas2019, vendas2020 in vendas_produtos]
maior_venda = max(vendas_2019)
mais_vendidos = [
    produto
    for produto, vendas2019, vendas2020 in vendas_produtos
    if vendas2019 == maior_venda
]

print(vendas_2019)
print(f"Maior venda de 2019: {maior_venda}")
print(f"Produto que mais vendeu em 2019: {mais_vendidos[0]}")
