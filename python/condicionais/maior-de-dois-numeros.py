# Maior de dois números
# ---------------------------------------------------------------------------
# Objetivo : ler dois números e mostrar o maior deles, avisando quando forem
#            iguais.
# Entrada  : dois números reais, um por linha.
# Saída    : o maior número ou o aviso de igualdade.
# Exemplo  : Entrada:
#            3
#            9
#            Saída:
#            O maior número é 9.0

numero1 = float(input("Primeiro número: "))
numero2 = float(input("Segundo número: "))

if numero1 > numero2:
    print(f"O maior número é {numero1}")
elif numero2 > numero1:
    print(f"O maior número é {numero2}")
else:
    print("Os números são iguais")
