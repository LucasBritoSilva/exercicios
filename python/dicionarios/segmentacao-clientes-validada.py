# Segmentação de clientes com validação
# ---------------------------------------------------------------------------
# Objetivo : segmentar clientes com os limites guardados em uma lista de
#            tuplas, rejeitando com try/except compras que não são números.
# Entrada  : o nome do cliente e o total de compras, um por linha, repetindo o
#            total inválido; "sair" no nome encerra.
# Saída    : o segmento de cada cliente.
# Exemplo  : Entrada:
#            João
#            mil
#            1000
#            Maria
#            5000
#            José
#            5000.01
#            sair
#            Saída:
#            Entrada inválida. Por favor, digite um número para compras.
#            João: Segmento do Cliente = Bronze
#            Maria: Segmento do Cliente = Prata
#            José: Segmento do Cliente = Ouro

segmentos = [(1000, "Bronze"), (5000, "Prata"), (float("inf"), "Ouro")]
segmentos_clientes = {}

while True:
    nome = input("Digite o nome do cliente (ou 'sair' para sair): ")

    if nome.strip().lower() == "sair":
        break

    while True:
        try:
            compras = float(input("Digite o total de compras: "))
            break
        except ValueError:
            print("Entrada inválida. Por favor, digite um número para compras.")

    for limite, segmento in segmentos:
        if compras <= limite:
            segmentos_clientes[nome] = segmento
            break

for nome, segmento in segmentos_clientes.items():
    print(f"{nome}: Segmento do Cliente = {segmento}")
