# Lista de compras com dicionário
# ---------------------------------------------------------------------------
# Objetivo : lista de compras que guarda a quantidade de cada item em um
#            dicionário, sem diferenciar maiúsculas de minúsculas, e avisa
#            sobre opções inválidas. Ao remover, a quantidade informada é
#            descontada.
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

lista_compras = {}

while True:
    print("1 Adicionar item")
    print("2 Remover item")
    print("3 Ver lista")
    print("4 Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        item = input("Digite um item: ").strip().lower()
        quantidade = int(input("Digite a quantidade: "))
        lista_compras[item] = lista_compras.get(item, 0) + quantidade
    elif opcao == "2":
        item = input("Digite um item: ").strip().lower()
        quantidade = int(input("Digite a quantidade: "))

        if item not in lista_compras:
            print("Item não está na lista")
        elif quantidade >= lista_compras[item]:
            del lista_compras[item]
        else:
            lista_compras[item] -= quantidade
    elif opcao == "3":
        print(lista_compras)
    elif opcao == "4":
        break
    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")
