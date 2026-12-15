# Calculadora de somas e subtrações
# ---------------------------------------------------------------------------
# Objetivo : calcular expressões com inteiros de 0 a 100 e os operadores + e -,
#            percorrendo a expressão caractere por caractere.
# Entrada  : para cada caso, a quantidade de operandos m e, na linha seguinte,
#            a expressão sem espaços. A entrada termina quando m = 0.
# Saída    : "Teste N", o resultado e uma linha em branco, para cada caso.
# Exemplo  : Entrada:
#            3
#            3+7-22
#            0
#            Saída:
#            Teste 1
#            -12
#            (linha em branco)


def calcular(expressao):
    total = 0
    numero = 0
    sinal = 1  # 1 para somar, -1 para subtrair

    for caractere in expressao:
        if caractere == "+" or caractere == "-":
            total += sinal * numero
            numero = 0
            sinal = 1 if caractere == "+" else -1
        else:
            # Monta números com mais de um dígito
            numero = numero * 10 + int(caractere)

    # O último número não é seguido de operador
    return total + sinal * numero


teste = 1
m = int(input())

while m != 0:
    expressao = input()

    print(f"Teste {teste}")
    print(calcular(expressao))
    print()

    teste += 1
    m = int(input())
