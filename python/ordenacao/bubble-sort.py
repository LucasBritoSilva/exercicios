# Bubble Sort (ordenação por bolhas) com parada antecipada
# ---------------------------------------------------------------------------
# Objetivo : ordenar os inteiros em ordem crescente. Cada passagem troca
#            vizinhos fora de ordem e leva o maior valor restante ao fim do
#            trecho. Uma passagem sem trocas encerra a ordenação.
# Entrada  : não há entrada pelo teclado. O vetor está definido no código.
# Saída    : o vetor antes e depois da ordenação.
# Exemplo  : Entrada:
#            Vetor fixo: 5 2 8 1 4
#            Saída:
#            Antes:  5 2 8 1 4
#            Depois: 1 2 4 5 8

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
