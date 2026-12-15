# Palíndromo numérico sem usar string
# ---------------------------------------------------------------------------
# Objetivo : verificar se um número é igual ao seu inverso. Os dígitos são
#            invertidos com divisão inteira e resto, sem converter o número
#            para string.
# Entrada  : um inteiro não negativo.
# Saída    : SIM se for palíndromo, NAO caso contrário.
# Exemplo  : Entrada:
#            1221
#            Saída:
#            SIM

numero = int(input())

restante = numero  # cópia, para preservar o número original
invertido = 0

while restante > 0:
    invertido = invertido * 10 + restante % 10
    restante //= 10

if invertido == numero:
    print("SIM")
else:
    print("NAO")
