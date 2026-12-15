# Aproximação do seno por série
# ---------------------------------------------------------------------------
# Objetivo : calcular x - x^3/3! + x^5/5! - x^7/7! + ... usando n termos.
#            Aqui n é a QUANTIDADE DE TERMOS (e não o índice do último termo),
#            que é a leitura compatível com os exemplos. Para n = 0 a soma é
#            vazia e vale 0.
# Entrada  : x (real maior que 0) e n (inteiro maior ou igual a 0), um por
#            linha.
# Saída    : a aproximação com 4 casas decimais.
# Exemplo  : Entrada:
#            2.4
#            4
#            Saída:
#            0.6686


def seno(x, n):
    soma = 0.0
    termo = x

    for j in range(n):
        soma += termo
        # Próximo termo: troca o sinal e aumenta o grau em 2
        termo *= -x * x / ((2 * j + 2) * (2 * j + 3))

    return soma


x = float(input())
n = int(input())

print(f"{seno(x, n):.4f}")
