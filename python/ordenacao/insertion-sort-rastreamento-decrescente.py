"""Insertion Sort decrescente com rastreamento e contagem."""

def main():
    v = [3, 8, 5, 9, 1]
    deslocamentos = 0
    print("Vetor inicial:", *v)

    for i in range(1, len(v)):
        chave = v[i]
        j = i - 1

        while j >= 0 and v[j] < chave:
            v[j + 1] = v[j]
            j -= 1
            deslocamentos += 1
        v[j + 1] = chave

        print(f"Passo {i}: chave {chave} inserida na posicao {j + 1} ->", *v)

    print("Deslocamentos:", deslocamentos)


if __name__ == "__main__":
    main()
