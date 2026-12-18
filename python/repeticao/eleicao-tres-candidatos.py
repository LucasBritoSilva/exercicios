# Eleição com três candidatos
# ---------------------------------------------------------------------------
# Objetivo : registrar o voto de cada eleitor e mostrar o total de cada um dos
#            três candidatos.
# Entrada  : o número de eleitores e o voto (1, 2 ou 3) de cada um, um por
#            linha. Outros números não são contados.
# Saída    : os votos de cada candidato.
# Exemplo  : Entrada:
#            4
#            1
#            3
#            1
#            2
#            Saída:
#            Candidato 1: 2 voto(s)
#            Candidato 2: 1 voto(s)
#            Candidato 3: 1 voto(s)

eleitores = int(input("Número de eleitores: "))
candidato1 = 0
candidato2 = 0
candidato3 = 0

for eleitor in range(1, eleitores + 1):
    voto = int(input(f"Voto do eleitor {eleitor} (1, 2 ou 3): "))

    if voto == 1:
        candidato1 += 1
    elif voto == 2:
        candidato2 += 1
    elif voto == 3:
        candidato3 += 1

print(f"Candidato 1: {candidato1} voto(s)")
print(f"Candidato 2: {candidato2} voto(s)")
print(f"Candidato 3: {candidato3} voto(s)")
