# Cadastro e consulta de estoque com validação de entradas
# ---------------------------------------------------------------------------
# Objetivo : gerenciar um estoque de produtos com código, nome, preço e
#            quantidade, repetindo a leitura quando uma entrada é inválida.
# Entrada  : a opção do menu (1 = cadastrar, 2 = listar, 3 = buscar,
#            0 = sair). No cadastro, são pedidos código único e não vazio,
#            nome não vazio, preço finito e não negativo e quantidade
#            inteira não negativa. O preço aceita ponto ou vírgula decimal.
#            Na busca, é pedido um termo não vazio, sem diferenciar
#            maiúsculas de minúsculas.
# Saída    : mensagens de validação, confirmação do cadastro, listagem em
#            ordem de código ou produtos encontrados, até o usuário sair.
# Exemplo  : Entrada:
#            x
#            3
#            caderno
#            0
#            Saída (resumo):
#            Opção inválida, tente novamente.
#            P002  Caderno 96 folhas     R$  18.90  qtd:  40
#            Programa Encerrado.

import math

estoque = {
    "P001": {
        "nome": "Caneta Azul",
        "preco": 2.50,
        "quantidade": 100,
    },
    "P002": {
        "nome": "Caderno 96 folhas",
        "preco": 18.90,
        "quantidade": 40,
    },
    "P003": {
        "nome": "Caneta Vermelha",
        "preco": 2.50,
        "quantidade": 0,
    },
}

def ler_opcao():
    print("=== ESTOQUE ===\n1) Cadastrar produto\n2) Listar produtos\n3) Buscar por nome\n0) Sair")
    while True:
        texto = input("Opção: ").strip()
        if texto in ("0", "1", "2", "3"):
            return int(texto)
        print("Opção inválida, tente novamente.")

def ler_codigo(estoque):
    while True:
        cod = input("Digite o código do produto: ").strip().upper()
        if cod == "":
            print("O código não pode ser vazio.")
        elif cod in estoque:
            print(f"{cod} já está sendo usado.")
        else:
            return cod

def ler_nome():
    while True:
        nome = input("Digite o nome do produto: ").strip()
        if nome != "":
            return nome
        print("O nome não pode ser vazio.")

def ler_preco():
    while True:
        texto = input("Digite o preço do produto: ").strip().replace(",", ".")
        try:
            preco = float(texto)
        except ValueError:
            print("Preço inválido, digite um número.")
            continue
        if not math.isfinite(preco):
            print("Preço inválido, digite um número.")
        elif preco < 0:
            print("O preço não pode ser negativo.")
        else:
            return preco

def ler_quantidade():
    while True:
        texto = input("Digite a quantidade do produto em estoque: ").strip()
        try:
            quantidade = int(texto)
        except ValueError:
            print("Quantidade inválida, digite um número inteiro.")
            continue
        if quantidade < 0:
            print("A quantidade deve ser 0 ou mais.")
        else:
            return quantidade

def cadastrar(estoque):
    cod = ler_codigo(estoque)
    nome = ler_nome()
    preco = ler_preco()
    quantidade = ler_quantidade()
    estoque[cod] = {"nome": nome, "preco": preco, "quantidade": quantidade}
    print(f"Produto {cod} cadastrado.")

def listar(estoque):
    if not estoque:
        print("Nenhum produto cadastrado.")
        return
    for codigo in sorted(estoque):
        produto = estoque[codigo]
        nome = produto["nome"]
        preco = produto["preco"]
        quantidade = produto["quantidade"]
        print(f"{codigo:<4}  {nome:<20}  R$ {preco:6.2f}  qtd: {quantidade:3}")
    print(f"{len(estoque)} produto(s).")

def buscar(estoque):
    item = input("Qual produto quer buscar? ").strip()
    while item == "":
        item = input("O termo não pode ser vazio, qual produto quer buscar? ").strip()
    itemm = item.lower()
    nenhum = True
    for codigo in sorted(estoque):
        produto = estoque[codigo]
        nome = produto["nome"].lower()
        preco = produto["preco"]
        quantidade = produto["quantidade"]
        if itemm in nome:
            print(f"{codigo:<4}  {produto['nome']:<20}  R$ {preco:6.2f}  qtd: {quantidade:3}")
            nenhum = False
    if nenhum:
        print(f'Nenhum produto encontrado para "{item}".')

if __name__ == "__main__":
    opcao = ler_opcao()
    while opcao != 0:
        if opcao == 1:
            print()
            cadastrar(estoque)
            print()
            opcao = ler_opcao()
        elif opcao == 2:
            print()
            listar(estoque)
            print()
            opcao = ler_opcao()
        elif opcao == 3:
            print()
            buscar(estoque)
            print()
            opcao = ler_opcao()
    print("Programa Encerrado.")