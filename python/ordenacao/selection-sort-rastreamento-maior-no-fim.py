"""Selection Sort crescente (maior no fim), com rastreamento."""

def main():
    v = [4, 7, 2, 9, 5]
    n = len(v)
    print("Vetor inicial:", *v)

    for i in range(n - 1):
        ultimo = n - 1 - i
        pos = 0
        for j in range(1, ultimo + 1):
            if v[j] > v[pos]:
                pos = j

        maior = v[pos]
        v[pos], v[ultimo] = v[ultimo], v[pos]
        print(f"Passo {i + 1}: maior = {maior} (posicao {pos}) vai para a posicao {ultimo} ->", *v)

    print("Vetor ordenado:", *v)


if __name__ == "__main__":
    main()
