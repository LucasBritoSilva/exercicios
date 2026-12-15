# Leitura segura de quantidade
# ---------------------------------------------------------------------------
# Objetivo : ler a quantidade retirada de um produto do estoque, repetindo a
#            pergunta até receber um inteiro dentro do intervalo permitido.
# Entrada  : a quantidade retirada de "Parafuso M6" (1 a 50), uma tentativa por
#            linha, até o valor ser aceito. Texto, entrada vazia e valores fora
#            do intervalo são rejeitados com uma mensagem de erro.
# Saída    : a confirmação da saída registrada.
# Exemplo  : Entrada:
#            abc
#
#            0
#            51
#            -4
#            12
#            Saída (resumo):
#            Digite um número inteiro.
#            Digite um número inteiro.
#            O valor deve estar entre 1 e 50.
#            O valor deve estar entre 1 e 50.
#            O valor deve estar entre 1 e 50.
#            Saída registrada: 12 unidades de Parafuso M6.


def ler_inteiro(mensagem, minimo, maximo):
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro.")
            continue

        if valor < minimo or valor > maximo:
            print(f"O valor deve estar entre {minimo} e {maximo}.")
        else:
            return valor


if __name__ == "__main__":
    quantidade = ler_inteiro("Quantidade retirada de Parafuso M6 (1 a 50): ", 1, 50)
    print(f"Saída registrada: {quantidade} unidades de Parafuso M6.")