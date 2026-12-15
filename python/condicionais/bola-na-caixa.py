# Bola de boliche na caixa
# ---------------------------------------------------------------------------
# Objetivo : verificar se a bola cabe na caixa, ou seja, se o diâmetro é menor
#            ou igual a todas as três dimensões.
# Entrada  : o diâmetro da bola (inteiro) na primeira linha; a altura, a
#            largura e a profundidade da caixa (inteiros) na segunda.
# Saída    : S se a bola couber, N caso contrário.
# Exemplo  : Entrada:
#            3
#            2 3 5
#            Saída:
#            N

diametro = int(input())
altura, largura, profundidade = map(int, input().split())

if diametro <= altura and diametro <= largura and diametro <= profundidade:
    print("S")
else:
    print("N")
