# Conceito pela média
# ---------------------------------------------------------------------------
# Objetivo : calcular a média de duas notas e atribuir o conceito: acima de 9
#            até 10: A | acima de 7.5 até 9: B | acima de 6 até 7.5: C | acima
#            de 4 até 6: D | de 0 até 4: E.
# Entrada  : duas notas de 0 a 10 (reais), uma por linha.
# Saída    : a média com 2 casas decimais e o conceito.
# Exemplo  : Entrada:
#            9
#            9
#            Saída:
#            Média: 9.00
#            Conceito: B

nota1 = float(input("Primeira nota: "))
nota2 = float(input("Segunda nota: "))

media = (nota1 + nota2) / 2

if media > 9:
    conceito = "A"
elif media > 7.5:
    conceito = "B"
elif media > 6:
    conceito = "C"
elif media > 4:
    conceito = "D"
else:
    conceito = "E"

print(f"Média: {media:.2f}")
print(f"Conceito: {conceito}")
