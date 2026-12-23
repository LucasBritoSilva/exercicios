"""Selection Sort crescente (menor no início)."""

def selection_sort(v):
    n = len(v)
    for i in range(n - 1):
        indice_menor = i
        for j in range(i + 1, n):
            if v[j] < v[indice_menor]:
                indice_menor = j

        if indice_menor != i:
            v[i], v[indice_menor] = v[indice_menor], v[i]


def main():
    v = [5, 2, 8, 1, 4]
    print("Antes: ", *v)
    selection_sort(v)
    print("Depois:", *v)


if __name__ == "__main__":
    main()
