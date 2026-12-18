# Média, maior e menor de quatro notas
# ---------------------------------------------------------------------------
# Objetivo : guardar quatro notas em uma lista e mostrar a média, a maior e a
#            menor.
# Entrada  : quatro notas (reais), uma por linha.
# Saída    : a média com 2 casas decimais, a maior e a menor nota.
# Exemplo  : Entrada:
#            7
#            9.5
#            4
#            8
#            Saída:
#            Média: 7.12
#            Maior nota: 9.5
#            Menor nota: 4.0

notas = []

for numero in range(1, 5):
    notas.append(float(input(f"Nota {numero}: ")))

media = sum(notas) / len(notas)

print(f"Média: {media:.2f}")
print(f"Maior nota: {max(notas)}")
print(f"Menor nota: {min(notas)}")
