# Conversor de moedas pelo símbolo do valor
# ---------------------------------------------------------------------------
# Objetivo : identificar a moeda de origem pelo símbolo digitado junto do
#            valor, como R$50 ou US$20, e converter com as cotações fictícias
#            do curso.
# Entrada  : o valor com o símbolo (R$, US$ ou BTC) e a moeda de destino, um
#            por linha. A vírgula decimal é aceita.
# Saída    : o valor convertido ou o aviso de conversão impossível.
# Exemplo  : Entrada:
#            R$50
#            US$
#            Saída:
#            50.0 R$ = 9.70 US$

dic_conversoes = {
    'R$-US$': 0.194,
    'US$-R$': 5.15,
    'R$-BTC': 2.857e-06,
    'BTC-R$': 350000,
    'BTC-US$': 67961.16,
    'US$-BTC': 1.4714e-05,
}

texto = input("Valor com o símbolo da moeda (ex.: R$50): ").replace(" ", "").upper()
destino = input("Moeda de destino (R$, US$ ou BTC): ").strip().upper()

origem = ""

for simbolo in ["R$", "US$", "BTC"]:
    if texto.startswith(simbolo):
        origem = simbolo

conversao = f"{origem}-{destino}"

if conversao not in dic_conversoes:
    print("Essa conversão não é possível")
else:
    valor = float(texto.removeprefix(origem).replace(",", "."))
    convertido = valor * dic_conversoes[conversao]

    if destino == "BTC":
        print(f"{valor} {origem} = {convertido:.8f} {destino}")
    else:
        print(f"{valor} {origem} = {convertido:.2f} {destino}")
