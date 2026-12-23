"""Quick Sort crescente com particionamento de Lomuto (pivô no final)."""

def particionar(v, inicio, fim):
    pivo = v[fim]
    i = inicio - 1

    for j in range(inicio, fim):
        if v[j] <= pivo:
            i += 1
            v[i], v[j] = v[j], v[i]

    v[i + 1], v[fim] = v[fim], v[i + 1]
    return i + 1


def quick_sort(v, inicio, fim):
    if inicio >= fim:
        return
    p = particionar(v, inicio, fim)
    quick_sort(v, inicio, p - 1)
    quick_sort(v, p + 1, fim)


def main():
    v = [5, 2, 8, 1, 4]
    print("Antes: ", *v)
    quick_sort(v, 0, len(v) - 1)
    print("Depois:", *v)


if __name__ == "__main__":
    main()
