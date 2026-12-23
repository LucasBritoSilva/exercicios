# Bubble Sort com contagem de trocas
# ---------------------------------------------------------------------------
# Objetivo : ordenar os inteiros em ordem crescente e contar cada troca entre
#            vizinhos. O Bubble Sort termina assim que uma passagem não
#            realiza trocas.
# Entrada  : 1) a quantidade n de números (de 1 a 100);
#            2) os n números inteiros, separados por espaço ou Enter.
# Saída    : o vetor ordenado e o total de trocas realizadas.
# Exemplo  : Entrada:
#            5
#            5 4 3 2 1
#            Saída:
#            Vetor ordenado: 1 2 3 4 5
#            Trocas: 10

def bubble_sort(v):
    n = len(v)
    trocas = 0
    for i in range(n - 1):
        houve_troca = False
        for j in range(n - 1 - i):
            if v[j] > v[j + 1]:
                v[j], v[j + 1] = v[j + 1], v[j]
                houve_troca = True
                trocas += 1
        if not houve_troca:
            break
    return trocas


def ler_inteiro(prompt, minimo, maximo):
    while True:
        try:
            valor = int(input(prompt))
            if minimo <= valor <= maximo:
                return valor
        except ValueError:
            pass
        print(f"Valor invalido. Digite um numero de {minimo} a {maximo}.")


def ler_vetor(n):
    print(f"Digite os {n} numeros inteiros (separados por espaco ou Enter):")
    v = []
    while len(v) < n:
        try:
            numeros = list(map(int, input().split()))
        except ValueError:
            print("Digite apenas numeros inteiros.")
            continue
        if len(numeros) > n - len(v):
            print(f"Digite no maximo {n - len(v)} numeros.")
            continue
        v.extend(numeros)
    return v


def main():
    n = ler_inteiro("Quantos numeros deseja ordenar (1 a 100)? ", 1, 100)
    v = ler_vetor(n)
    total_trocas = bubble_sort(v)
    print("Vetor ordenado:", *v)
    print("Trocas:", total_trocas)


if __name__ == "__main__":
    main()
