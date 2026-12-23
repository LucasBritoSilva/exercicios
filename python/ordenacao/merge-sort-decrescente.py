"""Merge Sort decrescente com vetor auxiliar local em cada merge."""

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
