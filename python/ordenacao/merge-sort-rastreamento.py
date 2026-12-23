"""Merge Sort crescente com rastreamento das divisões e comparações."""

def merge(v, inicio, meio, fim):
    esquerda = v[inicio:meio + 1]
    direita = v[meio + 1:fim + 1]
    n1 = len(esquerda)
    n2 = len(direita)
    comparacoes = 0

    print(f"\nMerge dos trechos [{inicio}..{meio}] e [{meio + 1}..{fim}]")
    print("Esquerda:", *esquerda)
    print("Direita:", *direita)

    i, j, k = 0, 0, inicio
    while i < n1 and j < n2:
        comparacoes += 1
        print(f"Comparando {esquerda[i]} e {direita[j]} -> ", end="")

        if esquerda[i] <= direita[j]:
            v[k] = esquerda[i]
            i += 1
        else:
            v[k] = direita[j]
            j += 1

        print(f"escolhe {v[k]}")
        k += 1

    while i < n1:
        v[k] = esquerda[i]
        i += 1
        k += 1

    while j < n2:
        v[k] = direita[j]
        j += 1
        k += 1

    print(f"Trecho [{inicio}..{fim}] apos o merge:", *v[inicio:fim + 1])
    return comparacoes


def merge_sort(v, inicio, fim):
    if inicio >= fim:
        return 0

    meio = (inicio + fim) // 2
    print(f"\nDividindo trecho [{inicio}..{fim}] | meio = {meio}")

    comparacoes = merge_sort(v, inicio, meio)
    comparacoes += merge_sort(v, meio + 1, fim)
    comparacoes += merge(v, inicio, meio, fim)
    return comparacoes


def main():
    v = [7, 3, 9, 1, 6, 2]
    print("Vetor inicial:", *v)
    comparacoes = merge_sort(v, 0, len(v) - 1)
    print("\nVetor ordenado:", *v)
    print("Total de comparacoes:", comparacoes)


if __name__ == "__main__":
    main()
