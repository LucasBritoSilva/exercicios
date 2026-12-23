# Ordenação e busca binária em um vetor
# ---------------------------------------------------------------------------
# Objetivo : ordenar o vetor em ordem crescente pelo método escolhido e
#            localizar um inteiro por busca binária. Se o vetor já estiver
#            ordenado, passar diretamente à busca.
# Entrada  : 1) o algoritmo: 1 = Bubble, 2 = Selection, 3 = Insertion;
#            2) a quantidade n de números (de 1 a 100);
#            3) os n números inteiros, separados por espaço ou Enter;
#            4) o número que deseja procurar.
# Saída    : o vetor lido, o vetor ordenado e a posição do número procurado
#            (a contagem de posições começa em 0) ou aviso de que não existe.
# Exemplo  : Entrada:
#            1
#            5
#            5 3 1 8 2
#            8
#            Saída:
#            Vetor lido: 5 3 1 8 2
#            Vetor ordenado: 1 2 3 5 8
#            Numero 8 encontrado na posicao 4 (a contagem comeca em 0).

def esta_ordenado(v):
    for i in range(len(v) - 1):
        if v[i + 1] < v[i]:
            return False
    return True


def ordenar_bubble(v):
    for i in range(len(v) - 1, 0, -1):
        for j in range(i):
            if v[j] > v[j + 1]:
                v[j], v[j + 1] = v[j + 1], v[j]


def ordenar_selection(v):
    n = len(v)
    for i in range(n - 1):
        menor = i
        for j in range(i + 1, n):
            if v[j] < v[menor]:
                menor = j
        v[i], v[menor] = v[menor], v[i]


def ordenar_insertion(v):
    for i in range(1, len(v)):
        chave = v[i]
        j = i - 1

        while j >= 0 and v[j] > chave:
            v[j + 1] = v[j]
            j -= 1

        v[j + 1] = chave


def busca_binaria(v, x):
    inicio = 0
    fim = len(v) - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2
        if v[meio] == x:
            return meio
        elif x < v[meio]:
            fim = meio - 1
        else:
            inicio = meio + 1

    return -1


def ler_inteiro(prompt, minimo, maximo):
    while True:
        try:
            valor = int(input(prompt))
            if minimo <= valor <= maximo:
                return valor
        except ValueError:
            pass
        print(f"Valor invalido. Digite um numero de {minimo} a {maximo}.")


def ler_vetor(n):
    print(f"Digite os {n} numeros inteiros (separados por espaco ou Enter):")
    v = []
    while len(v) < n:
        try:
            numeros = list(map(int, input().split()))
        except ValueError:
            print("Digite apenas numeros inteiros.")
            continue
        if len(numeros) > n - len(v):
            print(f"Digite no maximo {n - len(v)} numeros.")
            continue
        v.extend(numeros)
    return v


def main():
    print("Escolha o algoritmo de ordenacao:")
    print("  1 - Bubble Sort")
    print("  2 - Selection Sort")
    print("  3 - Insertion Sort")
    algoritmo = ler_inteiro("Opcao (1 a 3): ", 1, 3)
    n = ler_inteiro("Quantos numeros tem o vetor (1 a 100)? ", 1, 100)
    v = ler_vetor(n)
    print("Vetor lido:", *v)

    if esta_ordenado(v):
        print("O vetor ja estava ordenado; nenhuma ordenacao foi necessaria.")
    elif algoritmo == 1:
        ordenar_bubble(v)
    elif algoritmo == 2:
        ordenar_selection(v)
    else:
        ordenar_insertion(v)

    print("Vetor ordenado:", *v)
    while True:
        try:
            x = int(input("Digite o numero que deseja buscar: "))
            break
        except ValueError:
            print("Digite um numero inteiro.")
    posicao = busca_binaria(v, x)
    if posicao >= 0:
        print(f"Numero {x} encontrado na posicao {posicao} (a contagem comeca em 0).")
    else:
        print(f"Numero {x} nao encontrado no vetor.")


if __name__ == "__main__":
    main()
