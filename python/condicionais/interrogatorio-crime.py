# Interrogatório sobre um crime
# ---------------------------------------------------------------------------
# Objetivo : classificar a participação de uma pessoa pela quantidade de
#            respostas positivas: 2: Suspeita | 3 ou 4: Cúmplice | 5: Assassino
#            | menos de 2: Inocente.
# Entrada  : a resposta (sim ou não) das cinco perguntas, uma por linha.
# Saída    : a classificação.
# Exemplo  : Entrada:
#            sim
#            sim
#            não
#            sim
#            não
#            Saída:
#            Cúmplice

positivas = 0

if input("Telefonou para a vítima? ").strip().lower() == "sim":
    positivas += 1
if input("Esteve no local do crime? ").strip().lower() == "sim":
    positivas += 1
if input("Mora perto da vítima? ").strip().lower() == "sim":
    positivas += 1
if input("Devia para a vítima? ").strip().lower() == "sim":
    positivas += 1
if input("Já trabalhou com a vítima? ").strip().lower() == "sim":
    positivas += 1

if positivas == 5:
    print("Assassino")
elif positivas >= 3:
    print("Cúmplice")
elif positivas == 2:
    print("Suspeita")
else:
    print("Inocente")
