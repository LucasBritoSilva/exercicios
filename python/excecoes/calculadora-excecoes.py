# Calculadora com tratamento de exceções
# ---------------------------------------------------------------------------
# Objetivo: realizar operações matemáticas tratando possíveis exceções.
# Entrada : dois números e uma operação matemática.
# Saída   : resultado da operação ou mensagem de erro.
# Exemplo : 10 / 2 = 5.0.

try:
    numero1 = float(input("Primeiro número: "))
    operacao = input("Operação (+, -, *, /): ")
    numero2 = float(input("Segundo número: "))

    if operacao == "+":
        resultado = numero1 + numero2
    elif operacao == "-":
        resultado = numero1 - numero2
    elif operacao == "*":
        resultado = numero1 * numero2
    elif operacao == "/":
        resultado = numero1 / numero2
    else:
        raise ValueError("Operação inválida.")

except ValueError as erro:
    print(f"Erro: {erro}")

except ZeroDivisionError:
    print("Não é possível dividir por zero.")

else:
    print(f"Resultado: {resultado:.2f}")
