# Aprovação com três notas
# ---------------------------------------------------------------------------
# Objetivo : calcular a média de três notas: 10 é "Aprovado com Distinção", a
#            partir de 7 é "Aprovado" e abaixo de 7 é "Reprovado".
# Entrada  : três notas (reais), uma por linha.
# Saída    : a situação do aluno e a média com 2 casas decimais.
# Exemplo  : Entrada:
#            10
#            10
#            10
#            Saída:
#            Aprovado com Distinção
#            Média: 10.00

nota1 = float(input("Primeira nota: "))
nota2 = float(input("Segunda nota: "))
nota3 = float(input("Terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

if media == 10:
    print("Aprovado com Distinção")
elif media >= 7:
    print("Aprovado")
else:
    print("Reprovado")

print(f"Média: {media:.2f}")
