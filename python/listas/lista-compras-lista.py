# Lista de compras com lista
# ---------------------------------------------------------------------------
# Objetivo : criar uma lista de compras com um menu para adicionar, remover e
#            ver itens, repetido até o usuário sair.
# Entrada  : a opção do menu (1 a 4) e, para adicionar ou remover, o nome do
#            item, um por linha.
# Saída    : o menu a cada volta e a lista quando pedida (o exemplo resume a
#            saída).
# Exemplo  : Entrada:
#            1
#            banana
#            1
#            maçã
#            3
#            2
#            banana
#            3
#            4
#            Saída (resumo):
#            ['banana', 'maçã']
#            ['maçã']

lista_compras = []

while True:
    print("1 Adicionar item")
    print("2 Remover item")
    print("3 Ver lista")
    print("4 Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        lista_compras.append(input("Digite um item: "))
    elif opcao == "2":
        item = input("Digite um item: ")

        if item in lista_compras:
            lista_compras.remove(item)
        else:
            print("Item não está na lista")
    elif opcao == "3":
        print(lista_compras)
    elif opcao == "4":
        break
