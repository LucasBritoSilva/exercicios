"""Bubble Sort decrescente sem parada antecipada, com rastreamento."""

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
