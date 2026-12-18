# Conversor de moedas
# ---------------------------------------------------------------------------
# Objetivo : converter um valor entre as moedas R$, US$ e BTC com as cotações
#            fictícias do curso, avisando quando a conversão não existe.
# Entrada  : a moeda de origem, a de destino e, se a conversão for possível, o
#            valor, um por linha.
# Saída    : o valor convertido ou o aviso de conversão impossível.
# Exemplo  : Entrada:
#            US$
#            R$
#            20
#            Saída:
#            20.0 US$ = 103.00 R$

dic_conversoes = {
    'R$-US$': 0.194,
    'US$-R$': 5.15,
    'R$-BTC': 2.857e-06,
    'BTC-R$': 350000,
    'BTC-US$': 67961.16,
    'US$-BTC': 1.4714e-05,
}

origem = input("Moeda de origem (R$, US$ ou BTC): ").strip().upper()
destino = input("Moeda de destino (R$, US$ ou BTC): ").strip().upper()
conversao = f"{origem}-{destino}"

if conversao not in dic_conversoes:
    print("Essa conversão não é possível")
else:
    valor = float(input("Valor a converter: "))
    convertido = valor * dic_conversoes[conversao]

    if destino == "BTC":
        print(f"{valor} {origem} = {convertido:.8f} {destino}")
    else:
        print(f"{valor} {origem} = {convertido:.2f} {destino}")
