# Selection Sort — rastreamento da variante "maior no fim"
# ---------------------------------------------------------------------------
# Objetivo : ordenar em ordem crescente, selecionando o maior valor do trecho
#            ainda não ordenado e trocando-o com o último elemento desse
#            trecho a cada passo.
# Entrada  : não há entrada pelo teclado. O vetor está definido no código.
# Saída    : o vetor inicial, o maior encontrado a cada passo e o vetor final.
# Exemplo  : Entrada:
#            Vetor fixo: 4 7 2 9 5
#            Saída:
#            Vetor inicial: 4 7 2 9 5
#            Passo 1: maior = 9 (posicao 3) vai para a posicao 4 -> 4 7 2 5 9
#            Passo 2: maior = 7 (posicao 1) vai para a posicao 3 -> 4 5 2 7 9
#            Passo 3: maior = 5 (posicao 1) vai para a posicao 2 -> 4 2 5 7 9
#            Passo 4: maior = 4 (posicao 0) vai para a posicao 1 -> 2 4 5 7 9
#            Vetor ordenado: 2 4 5 7 9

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
