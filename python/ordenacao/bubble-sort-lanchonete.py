"""Bubble Sort com flag aplicado às vendas da lanchonete."""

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
    vendas = [4, 3, 1, 5, 6, 7]
    print("Vendas originais:", *vendas)
    bubble_sort(vendas)
    print("Vendas ordenadas:", *vendas)


if __name__ == "__main__":
    main()
