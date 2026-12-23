# Bubble Sort — rastreamento (teste de mesa) em ordem DECRESCENTE
# ---------------------------------------------------------------------------
# Objetivo : ordenar do maior para o menor, trocando vizinhos quando o da
#            esquerda é menor. Executar as n - 1 passagens, mesmo que o vetor
#            já esteja ordenado.
# Entrada  : não há entrada pelo teclado. O vetor está definido no código.
# Saída    : o vetor após cada passagem e o total de comparações e de trocas.
# Exemplo  : Entrada:
#            Vetor fixo: 3 5 1 4
#            Saída:
#            Vetor inicial: 3 5 1 4
#            Passagem 1: 5 3 4 1
#            Passagem 2: 5 4 3 1
#            Passagem 3: 5 4 3 1
#            Comparacoes: 6
#            Trocas: 3

def main():
    v = [3, 5, 1, 4]
    n = len(v)
    comparacoes = 0
    trocas = 0
    print("Vetor inicial:", *v)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            comparacoes += 1
            if v[j] < v[j + 1]:
                v[j], v[j + 1] = v[j + 1], v[j]
                trocas += 1
        print(f"Passagem {i + 1}:", *v)

    print("Comparacoes:", comparacoes)
    print("Trocas:", trocas)


if __name__ == "__main__":
    main()
