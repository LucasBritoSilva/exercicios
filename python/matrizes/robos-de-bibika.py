# Robôs de Bibika
# ---------------------------------------------------------------------------
# Objetivo : no dia d, cada robô infecta as células a até d posições dele, na
#            mesma linha ou coluna. Só os robôs infectam: uma célula infectada
#            não vira uma nova fonte. Descobrir em que dia todas as células
#            estarão infectadas.
# Método   : para cada célula, achar a menor distância até um robô na sua linha
#            ou coluna. Isso é feito varrendo cada linha e cada coluna nos dois
#            sentidos, em tempo O(N*M). A resposta é a maior dessas distâncias.
# Entrada  : N e M (1 a 1000) e N linhas com M caracteres: "@" é um robô e "#"
#            é uma célula sem robô.
# Saída    : o dia em que tudo fica infectado, ou -1 se alguma célula não tem
#            robô na linha nem na coluna.
# Exemplo  : Entrada:
#            3 3
#            @##
#            @##
#            #@#
#            Saída:
#            2

SEM_ROBO = 10**9


def varrer(grade, distancia, celulas):
    # Percorre as células na ordem dada, medindo a distância ao último robô
    passos = SEM_ROBO

    for i, j in celulas:
        if grade[i][j] == "@":
            passos = 0
        elif passos < SEM_ROBO:
            passos += 1

        if passos < distancia[i][j]:
            distancia[i][j] = passos


n, m = map(int, input().split())
grade = [input() for i in range(n)]
distancia = [[SEM_ROBO] * m for i in range(n)]

for i in range(n):
    linha = [(i, j) for j in range(m)]
    varrer(grade, distancia, linha)        # da esquerda para a direita
    varrer(grade, distancia, linha[::-1])  # da direita para a esquerda

for j in range(m):
    coluna = [(i, j) for i in range(n)]
    varrer(grade, distancia, coluna)        # de cima para baixo
    varrer(grade, distancia, coluna[::-1])  # de baixo para cima

maior = max(max(linha) for linha in distancia)

if maior == SEM_ROBO:
    print(-1)
else:
    print(maior)
