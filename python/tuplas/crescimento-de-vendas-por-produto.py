# Comparação de vendas com o ano anterior com tuplas
# ---------------------------------------------------------------------------
# Objetivo : identificar, com unpacking de tuplas (produto, vendas2019,
#            vendas2020), os produtos que venderam mais em 2020 e o percentual
#            de crescimento.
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

for produto, vendas2019, vendas2020 in vendas_produtos:
    if vendas2020 > vendas2019:
        crescimento = vendas2020 / vendas2019 - 1
        print(
            f"{produto}: 2019 = {vendas2019} | 2020 = {vendas2020} | "
            f"crescimento = {crescimento:.1%}"
        )
