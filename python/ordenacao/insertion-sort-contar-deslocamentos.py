"""Insertion Sort crescente com contagem de deslocamentos."""

def insertion_sort(v):
    deslocamentos = 0
    for i in range(1, len(v)):
        chave = v[i]
        j = i - 1

        while j >= 0 and v[j] > chave:
            v[j + 1] = v[j]
            j -= 1
            deslocamentos += 1

        v[j + 1] = chave

    return deslocamentos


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
    total = insertion_sort(v)
    print("Vetor ordenado:", *v)
    print("Total de deslocamentos:", total)


if __name__ == "__main__":
    main()
