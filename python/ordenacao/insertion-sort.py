# Insertion Sort (ordenação por inserção)
# ---------------------------------------------------------------------------
# Objetivo : ordenar em ordem crescente, inserindo cada chave no trecho já
#            ordenado à esquerda. Os valores maiores que a chave são
#            deslocados uma posição à direita para abrir espaço.
# Entrada  : não há entrada pelo teclado. O vetor está definido no código.
# Saída    : o vetor antes e depois da ordenação.
# Exemplo  : Entrada:
#            Vetor fixo: 5 2 8 1 4
#            Saída:
#            Antes:  5 2 8 1 4
#            Depois: 1 2 4 5 8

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
