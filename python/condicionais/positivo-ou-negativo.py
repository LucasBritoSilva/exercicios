# Número positivo ou negativo
# ---------------------------------------------------------------------------
# Objetivo : informar se um valor é positivo, negativo ou zero.
# Entrada  : um número real.
# Saída    : a classificação do número.
# Exemplo  : Entrada:
#            -4
#            Saída:
#            O número é negativo

numero = float(input("Informe um número: "))

if numero > 0:
    print("O número é positivo")
elif numero < 0:
    print("O número é negativo")
else:
    print("O número é zero")
