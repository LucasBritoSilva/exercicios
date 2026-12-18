# Pedido de uma lanchonete
# ---------------------------------------------------------------------------
# Objetivo : somar um pedido pelo código dos itens: 100 Cachorro Quente 1.20 |
#            101 Bauru Simples 1.30 | 102 Bauru com ovo 1.50 | 103 Hambúrguer
#            1.20 | 104 Cheeseburguer 1.30 | 105 Refrigerante 1.00.
# Entrada  : o código e a quantidade de cada item, um por linha; o código 0
#            encerra o pedido. Códigos inexistentes são ignorados com um aviso.
# Saída    : o valor de cada item pedido e o total geral.
# Exemplo  : Entrada:
#            100
#            2
#            999
#            105
#            3
#            0
#            Saída:
#            Cachorro Quente x 2: R$ 2.40
#            Código inválido
#            Refrigerante x 3: R$ 3.00
#            Total do pedido: R$ 5.40

total = 0
codigo = input("Código do item (0 para encerrar): ")

while codigo != "0":
    if codigo == "100":
        nome = "Cachorro Quente"
        preco = 1.20
    elif codigo == "101":
        nome = "Bauru Simples"
        preco = 1.30
    elif codigo == "102":
        nome = "Bauru com ovo"
        preco = 1.50
    elif codigo == "103":
        nome = "Hambúrguer"
        preco = 1.20
    elif codigo == "104":
        nome = "Cheeseburguer"
        preco = 1.30
    elif codigo == "105":
        nome = "Refrigerante"
        preco = 1.00
    else:
        nome = ""

    if nome == "":
        print("Código inválido")
    else:
        quantidade = int(input("Quantidade: "))
        valor = preco * quantidade
        total += valor
        print(f"{nome} x {quantidade}: R$ {valor:.2f}")

    codigo = input("Código do item (0 para encerrar): ")

print(f"Total do pedido: R$ {total:.2f}")
