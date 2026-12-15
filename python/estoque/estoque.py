# Cadastro e consulta de estoque com menu
# ---------------------------------------------------------------------------
# Objetivo : gerenciar um estoque de produtos com código, nome, preço e
#            quantidade: cadastrar, listar e buscar por parte do nome.
# Entrada  : a opção do menu (1 = cadastrar, 2 = listar, 3 = buscar,
#            0 = sair). No cadastro, são pedidos código único, nome,
#            preço e quantidade não negativos. Na busca, é pedido o nome
#            ou parte dele, sem diferenciar maiúsculas de minúsculas.
# Saída    : a confirmação do cadastro, a listagem em ordem de código ou
#            os produtos encontrados, até o usuário sair.
# Exemplo  : Entrada:
#            3
#            caderno
#            0
#            Saída (resumo):
#            P002  Caderno 96 folhas     R$  18.90  qtd:  40
#            Programa Encerrado.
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
    return int(input("Opção: "))

def cadastrar(estoque):
    cod = input("Digite o código do produto: ").strip()
    nome = input("Digite o nome do produto: ").strip()
    preco = float(input("Digite o preço do produto: ").replace(",", "."))
    quantidade = int(input("Digite a quantidade do produto em estoque: "))
    while cod == "":
        cod = input("O termo não pode ser vazio, digite o código do produto: ").strip()
    while cod.upper() in estoque:
        cod = input(f"{cod} já está sendo usado, digite um código que ainda não foi utilizado: ")
        while cod == "":
            cod = input("O termo não pode ser vazio, digite o código do produto: ").strip()
    cod = cod.upper()
    while nome == "":
        nome = input("O termo não pode ser vazio, digite o nome do produto: ").strip()
    while preco < 0:
        preco = float(input("O produto não pode conter um preço negativo, digite o preço do produto: ").replace(",", "."))
    while quantidade < 0:
        quantidade = int(input("A quantidade deve ser 0 ou mais, digite a quantidade do produto em estoque: "))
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
    while opcao < 0 or opcao > 3:
        opcao = int(input("Opção inválida, tente novamente: "))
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
        else:
            opcao = int(input("Opção inválida, tente novamente: "))
    print("Programa Encerrado.")