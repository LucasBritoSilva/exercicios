# Cupom fiscal do açougue
# ---------------------------------------------------------------------------
# Objetivo : emitir o cupom de uma compra de um único tipo de carne. Preço por
#            kg até 5 kg e acima de 5 kg: File Duplo 4.90 e 5.80, Alcatra 5.90
#            e 6.80, Picanha 6.90 e 7.80. O cartão Tabajara dá 5% de desconto.
#            Os valores são os do enunciado.
# Entrada  : o tipo da carne, a quantidade em kg e o pagamento (C: cartão
#            Tabajara, D: dinheiro), um por linha.
# Saída    : o cupom com a carne, a quantidade, o preço total, o pagamento, o
#            desconto e o valor a pagar, ou o aviso de carne inválida.
# Exemplo  : Entrada:
#            Picanha
#            6
#            C
#            Saída:
#            --- CUPOM FISCAL ---
#            Carne: Picanha
#            Quantidade: 6.00 kg
#            Preço total: R$ 46.80
#            Pagamento: Cartão Tabajara
#            Desconto: R$ 2.34
#            Valor a pagar: R$ 44.46

tipo = input("Carne (File Duplo, Alcatra ou Picanha): ").strip().lower()
quantidade = float(input("Quantidade em kg: "))
pagamento = input("Pagamento (C - cartão Tabajara, D - dinheiro): ").strip().upper()

if tipo == "file duplo":
    preco = 4.90 if quantidade <= 5 else 5.80
elif tipo == "alcatra":
    preco = 5.90 if quantidade <= 5 else 6.80
elif tipo == "picanha":
    preco = 6.90 if quantidade <= 5 else 7.80
else:
    preco = 0

if preco == 0:
    print("Tipo de carne inválido")
else:
    total = preco * quantidade

    if pagamento == "C":
        forma = "Cartão Tabajara"
        desconto = total * 0.05
    else:
        forma = "Dinheiro"
        desconto = 0

    print("--- CUPOM FISCAL ---")
    print(f"Carne: {tipo.title()}")
    print(f"Quantidade: {quantidade:.2f} kg")
    print(f"Preço total: R$ {total:.2f}")
    print(f"Pagamento: {forma}")
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Valor a pagar: R$ {total - desconto:.2f}")
