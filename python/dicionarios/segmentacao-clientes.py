# Segmentação de clientes
# ---------------------------------------------------------------------------
# Objetivo : atribuir a cada cliente um segmento pelas compras totais: até
#            1000: Bronze | até 5000: Prata | acima: Ouro.
# Entrada  : o nome do cliente e o total de compras, um por linha; "sair" no
#            nome encerra.
# Saída    : o segmento de cada cliente.
# Exemplo  : Entrada:
#            João
#            100
#            Maria
#            2000
#            José
#            6000
#            sair
#            Saída:
#            João: Segmento do Cliente = Bronze
#            Maria: Segmento do Cliente = Prata
#            José: Segmento do Cliente = Ouro

segmentos_clientes = {}

while True:
    nome = input("Digite o nome do cliente (ou 'sair' para sair): ")

    if nome.strip().lower() == "sair":
        break

    compras = float(input("Digite o total de compras: "))

    if compras <= 1000:
        segmentos_clientes[nome] = "Bronze"
    elif compras <= 5000:
        segmentos_clientes[nome] = "Prata"
    else:
        segmentos_clientes[nome] = "Ouro"

for nome, segmento in segmentos_clientes.items():
    print(f"{nome}: Segmento do Cliente = {segmento}")
