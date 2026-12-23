"""Merge Sort crescente com vetor auxiliar compartilhado."""

def merge(v, aux, inicio, meio, fim):
    i = inicio
    j = meio + 1
    k = inicio

    while i <= meio and j <= fim:
        if v[i] <= v[j]:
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

    for p in range(inicio, fim + 1):
        v[p] = aux[p]


def merge_sort(v, aux, inicio, fim):
    if inicio >= fim:
        return
    meio = (inicio + fim) // 2
    merge_sort(v, aux, inicio, meio)
    merge_sort(v, aux, meio + 1, fim)
    merge(v, aux, inicio, meio, fim)


def main():
    v = [5, 2, 8, 1, 4]
    aux = [0] * len(v)
    print("Antes: ", *v)
    merge_sort(v, aux, 0, len(v) - 1)
    print("Depois:", *v)


if __name__ == "__main__":
    main()
