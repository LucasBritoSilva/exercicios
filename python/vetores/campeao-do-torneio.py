# Campeão do torneio
# ---------------------------------------------------------------------------
# Objetivo : descobrir o campeão de um torneio eliminatório com as equipes de A
#            até P. A cada rodada, os vencedores são guardados em uma nova
#            lista, até sobrar uma única equipe.
# Entrada  : 15 linhas com os gols da equipe à esquerda e da equipe à direita,
#            na ordem: 8 jogos das oitavas, 4 das quartas, 2 semifinais e a
#            final. Não há empates.
# Saída    : a letra da equipe campeã.
# Exemplo  : Entrada:
#            1 0
#            (a mesma linha repetida 15 vezes)
#            Saída:
#            A

equipes = list("ABCDEFGHIJKLMNOP")

while len(equipes) > 1:
    vencedores = []

    # Cada jogo é disputado por duas equipes vizinhas na lista
    for i in range(0, len(equipes), 2):
        gols_esquerda, gols_direita = map(int, input().split())

        if gols_esquerda > gols_direita:
            vencedores.append(equipes[i])
        else:
            vencedores.append(equipes[i + 1])

    equipes = vencedores

print(equipes[0])
