# Bubble Sort com flag — vendas da lanchonete
# ---------------------------------------------------------------------------
# Objetivo : ordenar em ordem crescente as quantidades de lanches vendidos
#            por seis atendentes. Uma variável indica se houve trocas na
#            passagem e permite encerrar a ordenação quando nenhuma troca
#            ocorre.
# Entrada  : não há entrada pelo teclado. O vetor está definido no código.
# Saída    : o vetor de vendas antes e depois da ordenação.
# Exemplo  : Entrada:
#            Vetor fixo: 4 3 1 5 6 7
#            Saída:
#            Vendas originais: 4 3 1 5 6 7
#            Vendas ordenadas: 1 3 4 5 6 7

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
    vendas = [4, 3, 1, 5, 6, 7]
    print("Vendas originais:", *vendas)
    bubble_sort(vendas)
    print("Vendas ordenadas:", *vendas)


if __name__ == "__main__":
    main()
