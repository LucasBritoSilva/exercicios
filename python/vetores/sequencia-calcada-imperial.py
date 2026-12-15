# Sequência da calçada imperial
# ---------------------------------------------------------------------------
# Objetivo : achar o maior tamanho de uma subsequência (mantida a ordem, sem
#            exigir elementos contíguos) que não tenha valores iguais seguidos.
#            De cada bloco de valores iguais é possível escolher apenas um,
#            então a resposta é a quantidade de blocos.
# Entrada  : a quantidade N (3 a 500) e depois N valores iguais a 1 ou 2, um
#            por linha.
# Saída    : o tamanho da maior subsequência.
# Exemplo  : Entrada:
#            5
#            1
#            1
#            1
#            2
#            1
#            Saída:
#            3

n = int(input())

blocos = 0
anterior = None

for i in range(n):
    valor = int(input())

    if valor != anterior:  # começa um novo bloco
        blocos += 1

    anterior = valor

print(blocos)
