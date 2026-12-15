# Série com Fibonacci e fatoriais
# ---------------------------------------------------------------------------
# Objetivo : calcular S = 1 - fib(3)/3! + fib(5)/5! + fib(7)/7! - fib(9)/9!
#            + fib(11)/11! + ... até o termo de índice k.
#            Atenção: os sinais não alternam de um em um. O enunciado é
#            inconsistente nesse ponto, e o padrão que reproduz os exemplos é
#            subtrair o termo quando o índice é múltiplo de 3 e somar nos
#            demais (-, +, +, -, +, +, ...).
# Entrada  : um inteiro ímpar k maior que 0.
# Saída    : o valor de S com 6 casas decimais.
# Exemplo  : Entrada:
#            7
#            Saída:
#            0.710913


def fibonacci(n):
    anterior, atual = 0, 1

    for i in range(n):
        anterior, atual = atual, anterior + atual

    return anterior


def calcular_serie(k):
    soma = 1.0
    fatorial = 1

    for i in range(3, k + 1, 2):
        fatorial *= (i - 1) * i  # de (i-2)! para i!
        termo = fibonacci(i) / fatorial

        if i % 3 == 0:
            soma -= termo
        else:
            soma += termo

    return soma


k = int(input())

print(f"{calcular_serie(k):.6f}")
