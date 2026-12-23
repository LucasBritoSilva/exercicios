"""Bubble Sort crescente com parada antecipada."""

def bubble_sort(v):
    n = len(v)
    for i in range(n - 1):
        trocou = False
        for j in range(n - 1 - i):
            if v[j] > v[j + 1]:
                v[j], v[j + 1] = v[j + 1], v[j]
                trocou = True
        if not trocou:
            break


def main():
    v = [5, 2, 8, 1, 4]
    print("Antes: ", *v)
    bubble_sort(v)
    print("Depois:", *v)


if __name__ == "__main__":
    main()
