"""Insertion Sort crescente."""

def insertion_sort(v):
    for i in range(1, len(v)):
        chave = v[i]
        j = i - 1

        while j >= 0 and v[j] > chave:
            v[j + 1] = v[j]
            j -= 1

        v[j + 1] = chave


def main():
    v = [5, 2, 8, 1, 4]
    print("Antes: ", *v)
    insertion_sort(v)
    print("Depois:", *v)


if __name__ == "__main__":
    main()
