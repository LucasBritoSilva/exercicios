# Insertion Sort — rastreamento (teste de mesa) em ordem DECRESCENTE
# ---------------------------------------------------------------------------
# Objetivo : ordenar do maior para o menor. A cada inserção, deslocar os
#            valores menores que a chave para a direita e mostrar a posição
#            em que a chave foi inserida.
# Entrada  : não há entrada pelo teclado. O vetor está definido no código.
# Saída    : o vetor inicial, cada inserção e o total de deslocamentos.
# Exemplo  : Entrada:
#            Vetor fixo: 3 8 5 9 1
#            Saída:
#            Vetor inicial: 3 8 5 9 1
#            Passo 1: chave 8 inserida na posicao 0 -> 8 3 5 9 1
#            Passo 2: chave 5 inserida na posicao 1 -> 8 5 3 9 1
#            Passo 3: chave 9 inserida na posicao 0 -> 9 8 5 3 1
#            Passo 4: chave 1 inserida na posicao 4 -> 9 8 5 3 1
#            Deslocamentos: 5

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
