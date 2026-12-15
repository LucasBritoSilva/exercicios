# Coleção de Pokémons
# ---------------------------------------------------------------------------
# Objetivo : descobrir quantas espécies faltam para completar a coleção de 151,
#            contando apenas os nomes distintos capturados.
# Entrada  : a quantidade de capturas N e depois N nomes, um por linha.
# Saída    : "Falta(m) X pokemon(s).".
# Exemplo  : Entrada:
#            3
#            Zubat
#            Zubat
#            Rattata
#            Saída:
#            Falta(m) 149 pokemon(s).

n = int(input())

capturados = set()  # um conjunto não guarda nomes repetidos

for i in range(n):
    capturados.add(input())

print(f"Falta(m) {151 - len(capturados)} pokemon(s).")
