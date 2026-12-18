# Relatório de vendas com validação
# ---------------------------------------------------------------------------
# Objetivo : guardar por vendedor o total e a quantidade de vendas, rejeitando
#            com try/except valores que não são números.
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

dados = {}

while True:
    nome = input("Digite o nome do vendedor (ou 'sair' para sair): ")

    if nome.strip().lower() == "sair":
        break

    while True:
        try:
            venda = float(input("Digite as vendas: "))
            break
        except ValueError:
            print("Entrada inválida. Por favor, digite um número para vendas.")

    if nome not in dados:
        dados[nome] = {"total_vendas": 0, "quantidade_vendas": 0}

    dados[nome]["total_vendas"] += venda
    dados[nome]["quantidade_vendas"] += 1

for nome, resumo in dados.items():
    total = resumo["total_vendas"]
    media = total / resumo["quantidade_vendas"]
    print(f"{nome}: Total de vendas = R$ {total:.2f}, Média de vendas = R$ {media:.2f}")
