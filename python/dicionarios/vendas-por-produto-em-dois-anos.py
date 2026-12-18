# Dicionário de vendas por produto
# ---------------------------------------------------------------------------
# Objetivo : transformar a lista de produtos e as listas de vendas de 2019 e
#            2020 em um dicionário no formato {produto: [vendas2019,
#            vendas2020]}, usando zip em duas etapas.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o dicionário montado.
# Exemplo  : Saída (resumo):
#            {'iphone': [558147, 951642], 'galaxy': [712350, 244295], 'ipad ...

produtos = [
    'iphone', 'galaxy', 'ipad', 'tv', 'máquina de café', 'kindle', 'geladeira',
    'adega', 'notebook dell', 'notebook hp', 'notebook asus',
    'microsoft surface', 'webcam', 'caixa de som', 'microfone',
    'câmera canon',
]
vendas2019 = [
    558147, 712350, 573823, 405252, 718654, 531580, 973139, 892292, 422760,
    154753, 887061, 438508, 237467, 489705, 328311, 591120,
]
vendas2020 = [
    951642, 244295, 26964, 787604, 867660, 78830, 710331, 646016, 694913,
    539704, 324831, 667179, 295633, 725316, 644622, 994303,
]

vendas = []

for venda_2019, venda_2020 in zip(vendas2019, vendas2020):
    vendas.append([venda_2019, venda_2020])

dicionario = dict(zip(produtos, vendas))

print(dicionario)
