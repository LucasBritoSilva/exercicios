# Comparação de duas strings
# ---------------------------------------------------------------------------
# Objetivo : mostrar o tamanho de duas strings e informar se têm o mesmo
#            comprimento e o mesmo conteúdo.
# Entrada  : duas strings, uma por linha.
# Saída    : o tamanho de cada uma e as duas comparações.
# Exemplo  : Entrada:
#            Brasil Hexa 2006
#            Brasil! Hexa 2006!
#            Saída:
#            Compara duas strings
#            Tamanho de "Brasil Hexa 2006": 16 caracteres
#            Tamanho de "Brasil! Hexa 2006!": 18 caracteres
#            As duas strings são de tamanhos diferentes.
#            As duas strings possuem conteúdo diferente.

print("Compara duas strings")

primeira = input("String 1: ")
segunda = input("String 2: ")

print(f'Tamanho de "{primeira}": {len(primeira)} caracteres')
print(f'Tamanho de "{segunda}": {len(segunda)} caracteres')

if len(primeira) == len(segunda):
    print("As duas strings têm o mesmo tamanho.")
else:
    print("As duas strings são de tamanhos diferentes.")

if primeira == segunda:
    print("As duas strings possuem o mesmo conteúdo.")
else:
    print("As duas strings possuem conteúdo diferente.")
