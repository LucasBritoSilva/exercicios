# Selection Sort (ordenação por seleção)
# ---------------------------------------------------------------------------
# Objetivo : ordenar em ordem crescente. A cada passo, selecionar o menor
#            valor do trecho ainda não ordenado e colocá-lo na primeira
#            posição desse trecho.
# Entrada  : não há entrada pelo teclado. O vetor está definido no código.
# Saída    : o vetor antes e depois da ordenação.
# Exemplo  : Entrada:
#            Vetor fixo: 5 2 8 1 4
#            Saída:
#            Antes:  5 2 8 1 4
#            Depois: 1 2 4 5 8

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
