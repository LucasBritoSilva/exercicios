# Aprovação com duas notas
# ---------------------------------------------------------------------------
# Objetivo : calcular a média de duas notas parciais: 10 é "Aprovado com
#            Distinção", a partir de 7 é "Aprovado" e abaixo de 7 é
#            "Reprovado".
# Entrada  : duas notas (reais), uma por linha.
# Saída    : a situação do aluno.
# Exemplo  : Entrada:
#            7
#            7
#            Saída:
#            Aprovado

nota1 = float(input("Primeira nota: "))
nota2 = float(input("Segunda nota: "))

media = (nota1 + nota2) / 2

if media == 10:
    print("Aprovado com Distinção")
elif media >= 7:
    print("Aprovado")
else:
    print("Reprovado")
