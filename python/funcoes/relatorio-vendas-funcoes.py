# Relatório de vendas com funções
# ---------------------------------------------------------------------------
# Objetivo : o relatório de vendas validado organizado em funções:
#            solicitar_nome_vendedor, solicitar_vendas, atualizar_dados e
#            print_dados.
# Entrada  : o nome do vendedor e uma venda, um por linha, repetindo a venda
#            inválida; "sair" no nome encerra.
# Saída    : o total e a média de cada vendedor com 2 casas decimais.
# Exemplo  : Entrada:
#            João
#            1000
#            Maria
#            abc
#            2000
#            João
#            2000
#            Maria
#            3000
#            sair
#            Saída:
#            Entrada inválida. Por favor, digite um número para vendas.
#            João: Total de vendas = R$ 3000.00, Média de vendas = R$ 1500.00
#            Maria: Total de vendas = R$ 5000.00, Média de vendas = R$ 2500.00


def solicitar_nome_vendedor():
    return input("Digite o nome do vendedor (ou 'sair' para sair): ")


def solicitar_vendas():
    while True:
        try:
            return float(input("Digite as vendas: "))
        except ValueError:
            print("Entrada inválida. Por favor, digite um número para vendas.")


def atualizar_dados(dados, nome, venda):
    if nome not in dados:
        dados[nome] = {"total_vendas": 0, "quantidade_vendas": 0}

    dados[nome]["total_vendas"] += venda
    dados[nome]["quantidade_vendas"] += 1


def print_dados(dados):
    for nome, resumo in dados.items():
        total = resumo["total_vendas"]
        media = total / resumo["quantidade_vendas"]
        print(
            f"{nome}: Total de vendas = R$ {total:.2f}, "
            f"Média de vendas = R$ {media:.2f}"
        )


dados = {}

while True:
    nome = solicitar_nome_vendedor()

    if nome.strip().lower() == "sair":
        break

    atualizar_dados(dados, nome, solicitar_vendas())

print_dados(dados)
