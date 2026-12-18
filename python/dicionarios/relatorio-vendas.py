# Relatório de vendas por vendedor
# ---------------------------------------------------------------------------
# Objetivo : guardar as vendas de cada vendedor em uma lista dentro de um
#            dicionário e mostrar o total e a média com sum e len.
# Entrada  : o nome do vendedor e uma venda, um por linha; "sair" no nome
#            encerra.
# Saída    : o total e a média de cada vendedor.
# Exemplo  : Entrada:
#            João
#            100
#            Maria
#            200
#            João
#            300
#            sair
#            Saída:
#            João: Total de vendas = R$ 400.0, Média de vendas = R$ 200.0
#            Maria: Total de vendas = R$ 200.0, Média de vendas = R$ 200.0

vendas_por_vendedor = {}

while True:
    nome = input("Digite o nome do vendedor (ou 'sair' para sair): ")

    if nome.strip().lower() == "sair":
        break

    venda = float(input("Digite as vendas: "))

    if nome not in vendas_por_vendedor:
        vendas_por_vendedor[nome] = []

    vendas_por_vendedor[nome].append(venda)

for nome, vendas in vendas_por_vendedor.items():
    total = sum(vendas)
    media = total / len(vendas)
    print(f"{nome}: Total de vendas = R$ {total}, Média de vendas = R$ {media}")
