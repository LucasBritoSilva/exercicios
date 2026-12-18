# Média das notas bimestrais
# ---------------------------------------------------------------------------
# Objetivo : ler as 4 notas bimestrais de um aluno e mostrar a média.
# Entrada  : quatro notas (reais), uma por linha.
# Saída    : a média com 2 casas decimais.
# Exemplo  : Entrada:
#            7
#            8.5
#            6
#            9
#            Saída:
#            Média: 7.62

nota1 = float(input("Nota do 1º bimestre: "))
nota2 = float(input("Nota do 2º bimestre: "))
nota3 = float(input("Nota do 3º bimestre: "))
nota4 = float(input("Nota do 4º bimestre: "))

media = (nota1 + nota2 + nota3 + nota4) / 4

print(f"Média: {media:.2f}")
