# Ano bissexto
# ---------------------------------------------------------------------------
# Objetivo : informar se um ano é bissexto: múltiplo de 400, ou múltiplo de 4
#            que não seja múltiplo de 100.
# Entrada  : um ano (inteiro).
# Saída    : se o ano é ou não bissexto.
# Exemplo  : Entrada:
#            1900
#            Saída:
#            1900 não é um ano bissexto

ano = int(input("Informe o ano: "))

if ano % 400 == 0 or (ano % 4 == 0 and ano % 100 != 0):
    print(f"{ano} é um ano bissexto")
else:
    print(f"{ano} não é um ano bissexto")
