# Verifica se um vetor está ordenado
# ---------------------------------------------------------------------------
# Objetivo : verificar se cada inteiro é maior ou igual ao anterior. Valores
#            repetidos são permitidos. Um valor menor que o anterior indica
#            que o vetor está fora de ordem.
# Entrada  : 1) a quantidade n de números (de 1 a 100);
#            2) os n números inteiros, separados por espaço ou Enter.
# Saída    : "ORDENADO" ou "NAO ORDENADO".
# Exemplo  : Entrada:
#            3
#            1 2 3
#            Saída:
#            Resultado: ORDENADO (ordem crescente)
#
#            Entrada:
#            3
#            1 3 2
#            Saída:
#            Resultado: NAO ORDENADO

def verifica(v):
    for i in range(len(v) - 1):
        if v[i + 1] < v[i]:
            return False
    return True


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
    n = ler_inteiro("Quantos numeros tem o vetor (1 a 100)? ", 1, 100)
    v = ler_vetor(n)
    if verifica(v):
        print("Resultado: ORDENADO (ordem crescente)")
    else:
        print("Resultado: NAO ORDENADO")


if __name__ == "__main__":
    main()
