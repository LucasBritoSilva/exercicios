# Três números em ordem decrescente
# ---------------------------------------------------------------------------
# Objetivo : ler três números e mostrá-los do maior para o menor usando apenas
#            comparações e trocas.
# Entrada  : três números reais, um por linha.
# Saída    : os três números em ordem decrescente, um por linha.
# Exemplo  : Entrada:
#            4
#            10
#            7
#            Saída:
#            10.0
#            7.0
#            4.0

numero1 = float(input("Primeiro número: "))
numero2 = float(input("Segundo número: "))
numero3 = float(input("Terceiro número: "))

if numero1 < numero2:
    numero1, numero2 = numero2, numero1

if numero2 < numero3:
    numero2, numero3 = numero3, numero2

if numero1 < numero2:
    numero1, numero2 = numero2, numero1

print(numero1)
print(numero2)
print(numero3)
