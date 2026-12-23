# Merge Sort em ordem DECRESCENTE
# ---------------------------------------------------------------------------
# Objetivo : ordenar do maior para o menor. Dividir o vetor recursivamente e
#            intercalar as metades escolhendo primeiro o maior valor. Cada
#            intercalação usa um novo vetor auxiliar.
# Entrada  : não há entrada pelo teclado. O vetor está definido no código.
# Saída    : o vetor antes e depois da ordenação.
# Exemplo  : Entrada:
#            Vetor fixo: 8 3 6 2 7 1 5 4
#            Saída:
#            Antes:  8 3 6 2 7 1 5 4
#            Depois: 8 7 6 5 4 3 2 1

def merge(v, inicio, meio, fim):
    aux = [0] * (fim - inicio + 1)
    i = inicio
    j = meio + 1
    k = 0

    while i <= meio and j <= fim:
        if v[i] > v[j]:
            aux[k] = v[i]
            i += 1
        else:
            aux[k] = v[j]
            j += 1
        k += 1

    while i <= meio:
        aux[k] = v[i]
        i += 1
        k += 1

    while j <= fim:
        aux[k] = v[j]
        j += 1
        k += 1

    for a in range(fim - inicio + 1):
        v[inicio + a] = aux[a]


def merge_sort(v, inicio, fim):
    if inicio >= fim:
        return
    meio = (inicio + fim) // 2
    merge_sort(v, inicio, meio)
    merge_sort(v, meio + 1, fim)
    merge(v, inicio, meio, fim)


def main():
    v = [8, 3, 6, 2, 7, 1, 5, 4]
    print("Antes: ", *v)
    merge_sort(v, 0, len(v) - 1)
    print("Depois:", *v)


if __name__ == "__main__":
    main()
