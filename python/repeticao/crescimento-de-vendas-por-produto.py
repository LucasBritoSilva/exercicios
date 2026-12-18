# Comparação de vendas com o ano anterior
# ---------------------------------------------------------------------------
# Objetivo : identificar, com for e enumerate sobre listas paralelas, os
#            produtos que venderam mais em 2020 do que em 2019 e o percentual
#            de crescimento (vendas2020 / vendas2019 - 1).
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o produto, as vendas dos dois anos e o crescimento de cada um que
#            cresceu.
# Exemplo  : Saída (resumo):
#            iphone: 2019 = 558147 | 2020 = 951642 | crescimento = 70.5%
#            tv: 2019 = 405252 | 2020 = 787604 | crescimento = 94.3%
#            máquina de café: 2019 = 718654 | 2020 = 867660 | crescimento = ...
#            notebook dell: 2019 = 422760 | 2020 = 694913 | crescimento = 64.4%
#            notebook hp: 2019 = 154753 | 2020 = 539704 | crescimento = 248.8%
#            microsoft surface: 2019 = 438508 | 2020 = 667179 | crescimento ...
#            webcam: 2019 = 237467 | 2020 = 295633 | crescimento = 24.5%
#            caixa de som: 2019 = 489705 | 2020 = 725316 | crescimento = 48.1%
#            microfone: 2019 = 328311 | 2020 = 644622 | crescimento = 96.3%
#            câmera canon: 2019 = 591120 | 2020 = 994303 | crescimento = 68.2%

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

for posicao, produto in enumerate(produtos):
    antes = vendas2019[posicao]
    depois = vendas2020[posicao]

    if depois > antes:
        crescimento = depois / antes - 1
        print(f"{produto}: 2019 = {antes} | 2020 = {depois} | crescimento = {crescimento:.1%}")
