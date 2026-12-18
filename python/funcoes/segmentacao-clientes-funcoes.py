# Segmentação de clientes com funções
# ---------------------------------------------------------------------------
# Objetivo : a segmentação validada organizada em funções:
#            solicitar_nome_cliente, solicitar_total_compras, atribuir_segmento
#            e print_segmento_por_cliente. Os nomes são guardados em
#            minúsculas.
# Entrada  : o nome do cliente e o total de compras, um por linha, repetindo o
#            total inválido; "sair" no nome encerra.
# Saída    : o segmento de cada cliente.
# Exemplo  : Entrada:
#            João
#            mil
#            1000
#            MARIA
#            5000
#            José
#            6000
#            sair
#            Saída:
#            Entrada inválida. Por favor, digite um número para compras.
#            joão: Segmento do Cliente = Bronze
#            maria: Segmento do Cliente = Prata
#            josé: Segmento do Cliente = Ouro


def solicitar_nome_cliente():
    return input("Digite o nome do cliente (ou 'sair' para sair): ").strip().lower()


def solicitar_total_compras():
    while True:
        try:
            return float(input("Digite o total de compras: "))
        except ValueError:
            print("Entrada inválida. Por favor, digite um número para compras.")


def atribuir_segmento(compras, segmentos):
    for limite, segmento in segmentos:
        if compras <= limite:
            return segmento


def print_segmento_por_cliente(segmentos_clientes):
    for nome, segmento in segmentos_clientes.items():
        print(f"{nome}: Segmento do Cliente = {segmento}")


segmentos = [(1000, "Bronze"), (5000, "Prata"), (float("inf"), "Ouro")]
segmentos_clientes = {}

while True:
    nome = solicitar_nome_cliente()

    if nome == "sair":
        break

    compras = solicitar_total_compras()
    segmentos_clientes[nome] = atribuir_segmento(compras, segmentos)

print_segmento_por_cliente(segmentos_clientes)
