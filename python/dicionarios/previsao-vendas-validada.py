# Previsão de vendas com validação
# ---------------------------------------------------------------------------
# Objetivo : a previsão de vendas do próximo mês, rejeitando com try/except
#            valores que não são números e pedindo-os novamente.
# Entrada  : o nome do produto, as vendas do mês e a taxa em porcentagem, um
#            por linha; um valor inválido faz repetir as vendas e a taxa;
#            "sair" no nome encerra.
# Saída    : o aviso de entrada inválida e a previsão de cada produto.
# Exemplo  : Entrada:
#            iphone
#            muito
#            10000
#            10
#            sair
#            Saída (resumo):
#            Entrada inválida. Por favor, digite um número para vendas e ta ...
#            iphone: Previsão de vendas do próximo mês = R$ 11000.00

previsoes = {}

while True:
    produto = input("Digite o nome do produto (ou 'sair' para sair): ")

    if produto.strip().lower() == "sair":
        break

    while True:
        try:
            vendas = float(input("Digite as vendas do mês atual: "))
            taxa = float(input("Digite a taxa de crescimento (%): "))
            break
        except ValueError:
            print(
                "Entrada inválida. Por favor, digite um número para vendas e "
                "taxa de crescimento."
            )

    previsoes[produto] = vendas * (1 + taxa / 100)

for produto, previsao in previsoes.items():
    print(f"{produto}: Previsão de vendas do próximo mês = R$ {previsao:.2f}")
