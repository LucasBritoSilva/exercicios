# Heap Sort (ordenação por heap)
# ---------------------------------------------------------------------------
# Objetivo : ordenar em ordem crescente com um heap máximo. A cada extração,
#            trocar a raiz com o último elemento do heap, reduzir o heap e
#            restaurar sua ordem por peneiramento iterativo.
# Entrada  : não há entrada pelo teclado. O vetor está definido no código.
# Saída    : o vetor antes e depois da ordenação.
# Exemplo  : Entrada:
#            Vetor fixo: 5 2 8 1 4
#            Saída:
#            Antes:  5 2 8 1 4
#            Depois: 1 2 4 5 8

def peneirar(v, tam, i):
    while True:
        esq = 2 * i + 1
        dir = 2 * i + 2
        maior = i

        if esq < tam and v[esq] > v[maior]:
            maior = esq
        if dir < tam and v[dir] > v[maior]:
            maior = dir
        if maior == i:
            break

        v[i], v[maior] = v[maior], v[i]
        i = maior


def heap_sort(v):
    n = len(v)
    # Constrói o heap máximo.
    for i in range(n // 2 - 1, -1, -1):
        peneirar(v, n, i)

    # Move a raiz para o final e reduz o heap.
    for fim in range(n - 1, 0, -1):
        v[0], v[fim] = v[fim], v[0]
        peneirar(v, fim, 0)


def main():
    v = [5, 2, 8, 1, 4]
    print("Antes: ", *v)
    heap_sort(v)
    print("Depois:", *v)


if __name__ == "__main__":
    main()
