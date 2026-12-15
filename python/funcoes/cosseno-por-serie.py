# Aproximação do cosseno por série
# ---------------------------------------------------------------------------
# Objetivo : calcular 1 - x^2/2! + x^4/4! - x^6/6! + ... até a potência k.
#            Cada termo é obtido a partir do anterior, sem recalcular o
#            fatorial.
# Entrada  : x (real maior que 0) e k (inteiro par, maior ou igual a 0), um por
#            linha.
# Saída    : a aproximação com 4 casas decimais.
# Exemplo  : Entrada:
#            2.4
#            4
#            Saída:
#            -0.4976


def cosseno(x, k):
    soma = 1.0
    termo = 1.0

    for grau in range(2, k + 1, 2):
        # O sinal negativo faz os termos alternarem
        termo *= -x * x / ((grau - 1) * grau)
        soma += termo

    return soma


x = float(input())
k = int(input())

print(f"{cosseno(x, k):.4f}")
