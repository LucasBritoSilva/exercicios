# Matriz com colunas alternadas
# ---------------------------------------------------------------------------
# Objetivo : preencher uma matriz n x n com os números de 1 a n*n, coluna por
#            coluna: a primeira de cima para baixo, a segunda de baixo para
#            cima, e assim por diante.
# Entrada  : um inteiro n maior que 0.
# Saída    : a matriz, linha por linha, com uma tabulação depois de CADA
#            elemento, inclusive o último da linha.
# Exemplo  : Entrada:
#            3
#            Saída:
#            1	6	7	
#            2	5	8	
#            3	4	9	

n = int(input())
matriz = [[0] * n for i in range(n)]
valor = 1

for coluna in range(n):
    if coluna % 2 == 0:
        linhas = range(n)              # descendo
    else:
        linhas = range(n - 1, -1, -1)  # subindo

    for linha in linhas:
        matriz[linha][coluna] = valor
        valor += 1

for linha in matriz:
    for elemento in linha:
        print(elemento, end="\t")
    print()
