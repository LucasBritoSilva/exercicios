# Lista de compras com funções
# ---------------------------------------------------------------------------
# Objetivo : a lista de compras com dicionário organizada em funções:
#            mostrar_menu, adicionar_item, remover_item e ver_lista.
# Entrada  : a opção do menu (1 a 4) e, para adicionar ou remover, o item e a
#            quantidade (inteiro), um por linha.
# Saída    : o menu a cada volta e o dicionário quando pedido (o exemplo resume
#            a saída).
# Exemplo  : Entrada:
#            1
#            Banana
#            2
#            1
#            maçã
#            3
#            2
#            banana
#            1
#            5
#            3
#            4
#            Saída (resumo):
#            Opção inválida. Por favor, escolha uma opção válida.
#            {'banana': 1, 'maçã': 3}


def mostrar_menu():
    print("1 Adicionar item")
    print("2 Remover item")
    print("3 Ver lista")
    print("4 Sair")


def adicionar_item(lista_compras):
    item = input("Digite um item: ").strip().lower()
    quantidade = int(input("Digite a quantidade: "))
    lista_compras[item] = lista_compras.get(item, 0) + quantidade


def remover_item(lista_compras):
    item = input("Digite um item: ").strip().lower()
    quantidade = int(input("Digite a quantidade: "))

    if item not in lista_compras:
        print("Item não está na lista")
    elif quantidade >= lista_compras[item]:
        del lista_compras[item]
    else:
        lista_compras[item] -= quantidade


def ver_lista(lista_compras):
    print(lista_compras)


lista_compras = {}

while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_item(lista_compras)
    elif opcao == "2":
        remover_item(lista_compras)
    elif opcao == "3":
        ver_lista(lista_compras)
    elif opcao == "4":
        break
    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")
