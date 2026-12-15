# Gravity Boy
# ---------------------------------------------------------------------------
# Objetivo : atravessar uma fase correndo no chão ou no teto com o mínimo de
#            mudanças de gravidade. Altura 0 indica que não há apoio. Sem pular,
#            o personagem só continua no mesmo lado se o próximo bloco existir e
#            não for mais alto que o atual. A troca de gravidade pode ser feita
#            a qualquer momento, desde que haja apoio do outro lado.
# Método   : programação dinâmica com dois estados. Para cada posição, guarda-se
#            o menor número de trocas para chegar nela pelo teto e pelo chão.
#            Como todas as escolhas são comparadas, o resultado é o mínimo.
# Entrada  : um ou mais casos até o fim do arquivo. Cada caso tem N (1 a
#            100000), uma linha com as alturas do teto e outra com as do chão.
# Saída    : o número mínimo de trocas, uma linha por caso.
# Exemplo  : Entrada:
#            5
#            0 2 1 1 0
#            1 1 0 1 1
#            Saída:
#            2

import sys

IMPOSSIVEL = float("inf")


def minimo_de_trocas(teto, chao):
    # A escolha do lado inicial não conta como troca
    no_teto = 0 if teto[0] > 0 else IMPOSSIVEL
    no_chao = 0 if chao[0] > 0 else IMPOSSIVEL

    for i in range(1, len(teto)):
        novo_teto = IMPOSSIVEL
        novo_chao = IMPOSSIVEL

        if teto[i] > 0:
            novo_teto = no_chao + 1                   # vem do chão, trocando
            if teto[i] <= teto[i - 1]:
                novo_teto = min(novo_teto, no_teto)   # continua no teto

        if chao[i] > 0:
            novo_chao = no_teto + 1                   # vem do teto, trocando
            if chao[i] <= chao[i - 1]:
                novo_chao = min(novo_chao, no_chao)   # continua no chão

        no_teto = novo_teto
        no_chao = novo_chao

    return min(no_teto, no_chao)


# Lê todos os números de uma vez, até o fim da entrada
dados = list(map(int, sys.stdin.read().split()))
inicio = 0

while inicio < len(dados):
    n = dados[inicio]
    teto = dados[inicio + 1 : inicio + 1 + n]
    chao = dados[inicio + 1 + n : inicio + 1 + 2 * n]
    inicio += 1 + 2 * n

    print(minimo_de_trocas(teto, chao))
