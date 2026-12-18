# Previsão de vendas
# ---------------------------------------------------------------------------
# Objetivo : calcular as vendas previstas para o próximo mês de cada produto a
#            partir das vendas atuais e da taxa de crescimento.
# Entrada  : o nome do produto, as vendas do mês e a taxa em porcentagem, um
#            por linha; "sair" no nome encerra.
# Saída    : a previsão de cada produto com 2 casas decimais.
# Exemplo  : Entrada:
#            iphone
#            10000
#            10
#            capinha para iphone
#            200
#            20
#            sair
#            Saída:
#            iphone: Previsão de vendas do próximo mês = R$ 11000.00
#            capinha para iphone: Previsão de vendas do próximo mês = R$ 240.00

previsoes = {}

while True:
    produto = input("Digite o nome do produto (ou 'sair' para sair): ")

    if produto.strip().lower() == "sair":
        break

    vendas = float(input("Digite as vendas do mês atual: "))
    taxa = float(input("Digite a taxa de crescimento (%): "))
    previsoes[produto] = vendas * (1 + taxa / 100)

for produto, previsao in previsoes.items():
    print(f"{produto}: Previsão de vendas do próximo mês = R$ {previsao:.2f}")
